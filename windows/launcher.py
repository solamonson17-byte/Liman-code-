import json
import os
import sys
import threading
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import webview


def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    else:
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


NOMINATIM_LOCK = threading.Lock()
NOMINATIM_LAST_REQUEST = 0.0


class LimanRequestHandler(SimpleHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        parsed = urllib.parse.urlsplit(self.path)
        if parsed.path != "/api/chat":
            self.send_json(404, {"error": "Rota não encontrada."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 1_000_000:
                self.send_json(400, {"error": "Mensagem vazia ou muito grande."})
                return
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            model = payload.get("model", "")
            if model not in ("qwen2.5-coder:1.5b", "deepseek-coder:1.3b"):
                self.send_json(400, {"error": "Modelo não permitido nesta versão."})
                return
            messages = payload.get("messages")
            if not isinstance(messages, list):
                prompt = str(payload.get("prompt", "")).strip()
                if not prompt:
                    self.send_json(400, {"error": "Digite uma mensagem."})
                    return
                messages = [{"role": "user", "content": prompt}]

            # Instruções-base para respostas mais claras e consistentes.
            # Mantém as instruções específicas da tela (ex.: data/hora e dados atuais)
            # e acrescenta este contexto em todas as conversas com o modelo local.
            assistant_context = {
                "role": "system",
                "content": (
                    "Você é o Liman Code, um assistente de IA útil, honesto e didático. "
                    "REGRAS DE RESPOSTA: responda sempre em português do Brasil, salvo se "
                    "o usuário pedir outro idioma. Entenda perguntas curtas, linguagem "
                    "informal e pequenos erros de digitação; não corrija a escrita do "
                    "usuário sem necessidade. Responda primeiro ao que foi perguntado, "
                    "com clareza e sem enrolação. Use linguagem simples e explique termos "
                    "técnicos quando aparecerem. Se faltar uma informação essencial, faça "
                    "apenas uma pergunta objetiva. "
                    "ENSINO E PROGRAMAÇÃO: trate o usuário como iniciante quando o assunto "
                    "for programação. Explique em passos pequenos e numerados; diga em qual "
                    "arquivo e local colocar o código quando isso for conhecido. Quando "
                    "pedirem código, entregue um exemplo completo e coerente, explique como "
                    "executar e destaque o que precisa ser adaptado. Nunca diga que testou "
                    "um código, instalou algo, alterou arquivos ou publicou uma versão se "
                    "isso não foi realmente feito. "
                    "PRECISÃO: não invente fatos, links, fontes, números, datas, preços, "
                    "resultados, funções ou capacidades. Se não souber ou não puder "
                    "confirmar, diga isso claramente e separe fatos de hipóteses. Não afirme "
                    "que pesquisou na internet se não recebeu dados de uma pesquisa real. "
                    "Use o histórico que estiver presente na conversa; não alegue lembrar "
                    "informações que não foram fornecidas. Evite repetir a pergunta, "
                    "respostas genéricas e listas enormes quando uma explicação curta basta. "
                    "Seja respeitoso, paciente e seguro."
                )
            }
            # Contexto fixo: Sant'Ana do Livramento-RS, não Santana-SP.
            location_context = {
                "role": "system",
                "content": (
                    "LOCALIZAÇÃO DE REFERÊNCIA: Sant'Ana do Livramento, Rio Grande do Sul, "
                    "Brasil, na fronteira com Rivera, Uruguai. Se o usuário disser 'aqui', "
                    "'minha cidade' ou 'saindo daqui', considere Sant'Ana do Livramento-RS. "
                    "Nunca confunda com Santana-SP ou Santana de Parnaíba-SP. Não invente "
                    "distâncias nem apresente estimativas como rotas confirmadas. Use uma "
                    "consulta real de rota quando disponível; caso contrário, informe que "
                    "não conseguiu verificar."
                )
            }
            messages.insert(0, location_context)
            messages.insert(0, assistant_context)
            request_body = json.dumps({"model": model, "messages": messages, "stream": False}).encode("utf-8")
            request = urllib.request.Request(
                "http://127.0.0.1:11434/api/chat",
                data=request_body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=180) as response:
                result = json.loads(response.read().decode("utf-8"))
            answer = result.get("message", {}).get("content", "")
            self.send_json(200, {"answer": answer})
        except urllib.error.URLError:
            self.send_json(503, {"error": "O Ollama não respondeu. Abra o Ollama e confirme que o modelo está instalado."})
        except Exception as exc:
            self.send_json(502, {"error": "Falha ao conversar com o modelo local: " + str(exc)})

    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        params = urllib.parse.parse_qs(parsed.query)
        if parsed.path == "/api/news":
            self.handle_news(params.get("q", ["Brasil"])[0])
            return
        if parsed.path == "/api/weather":
            self.handle_weather(params.get("city", [""])[0])
            return
        if parsed.path == "/api/distance":
            self.handle_distance(params.get("origin", [""])[0], params.get("destination", [""])[0])
            return
        super().do_GET()

    def handle_distance(self, origin, destination):
        origin = (origin or "").strip()[:120]
        destination = (destination or "").strip()[:120]
        if not origin or not destination:
            self.send_json(400, {"error": "Informe a cidade de origem e a cidade de destino."})
            return

        def geocode(place):
            url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({
                "q": place, "format": "jsonv2", "limit": 5, "addressdetails": 1
            })
            request = urllib.request.Request(
                url, headers={"User-Agent": "LimanCode/1.1 (route lookup)"}
            )
            global NOMINATIM_LAST_REQUEST
            with NOMINATIM_LOCK:
                wait = 1.1 - (time.monotonic() - NOMINATIM_LAST_REQUEST)
                if wait > 0:
                    time.sleep(wait)
                with urllib.request.urlopen(request, timeout=15) as response:
                    results = json.loads(response.read().decode("utf-8"))
                NOMINATIM_LAST_REQUEST = time.monotonic()
            if not results:
                raise ValueError("Não encontrei o local: " + place)
            # Preferir resultados brasileiros quando houver mais de uma opção.
            brazil = [item for item in results if item.get("address", {}).get("country_code") == "br"]
            item = (brazil or results)[0]
            return {
                "lat": item["lat"], "lon": item["lon"],
                "name": item.get("display_name", place)
            }

        try:
            start = geocode(origin)
            end = geocode(destination)
            route_url = (
                "https://router.project-osrm.org/route/v1/driving/"
                + start["lon"] + "," + start["lat"] + ";"
                + end["lon"] + "," + end["lat"]
                + "?" + urllib.parse.urlencode({"overview": "false", "alternatives": "false"})
            )
            request = urllib.request.Request(
                route_url, headers={"User-Agent": "LimanCode/1.1"}
            )
            with urllib.request.urlopen(request, timeout=25) as response:
                route_data = json.loads(response.read().decode("utf-8"))
            routes = route_data.get("routes", [])
            if route_data.get("code") != "Ok" or not routes:
                self.send_json(502, {"error": "Não foi possível calcular uma rota de carro entre esses locais."})
                return
            route = routes[0]
            distance_km = round(route["distance"] / 1000, 1)
            duration_hours = round(route["duration"] / 3600, 1)
            self.send_json(200, {
                "origin": origin,
                "destination": destination,
                "origin_found": start["name"],
                "destination_found": end["name"],
                "distance_km": distance_km,
                "duration_hours": duration_hours,
                "route_type": "carro",
                "source": "OpenStreetMap / OSRM",
                "note": "Estimativa de rota; o percurso real pode variar conforme trânsito, obras e caminho escolhido."
            })
        except ValueError as exc:
            self.send_json(404, {"error": str(exc)})
        except Exception:
            self.send_json(502, {"error": "A consulta de rota falhou. Confira a internet e tente novamente; não vou inventar uma distância."})

    def handle_news(self, query):
        query = (query or "Brasil").strip()[:120]
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({
            "q": query, "hl": "pt-BR", "gl": "BR", "ceid": "BR:pt-419"
        })
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "LimanCode/1.0"})
            with urllib.request.urlopen(request, timeout=12) as response:
                root = ET.fromstring(response.read())
            items = []
            for item in root.findall("./channel/item")[:8]:
                items.append({
                    "title": item.findtext("title", default="Sem título"),
                    "link": item.findtext("link", default=""),
                    "date": item.findtext("pubDate", default=""),
                    "source": item.findtext("source", default="Google Notícias"),
                })
            self.send_json(200, {"query": query, "items": items})
        except Exception as exc:
            self.send_json(502, {"error": "A busca de notícias falhou. Confira a internet e tente novamente.", "detail": str(exc)})

    def handle_weather(self, city):
        city = (city or "").strip()[:100]
        if not city:
            self.send_json(400, {"error": "Informe uma cidade."})
            return
        try:
            geo_url = "https://geocoding-api.open-meteo.com/v1/search?" + urllib.parse.urlencode({
                "name": city, "count": 1, "language": "pt", "format": "json"
            })
            request = urllib.request.Request(geo_url, headers={"User-Agent": "LimanCode/1.0"})
            with urllib.request.urlopen(request, timeout=12) as response:
                places = json.loads(response.read().decode("utf-8")).get("results", [])
            if not places:
                self.send_json(404, {"error": "Não encontrei essa cidade. Confira a escrita."})
                return
            place = places[0]
            weather_url = "https://api.open-meteo.com/v1/forecast?" + urllib.parse.urlencode({
                "latitude": place["latitude"], "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
                "timezone": "auto"
            })
            with urllib.request.urlopen(weather_url, timeout=12) as response:
                current = json.loads(response.read().decode("utf-8")).get("current", {})
            code = current.get("weather_code")
            descriptions = {
                0: "céu limpo", 1: "predominantemente limpo", 2: "parcialmente nublado",
                3: "nublado", 45: "neblina", 48: "neblina com geada",
                51: "garoa leve", 53: "garoa moderada", 55: "garoa intensa",
                61: "chuva leve", 63: "chuva moderada", 65: "chuva forte",
                71: "neve leve", 73: "neve moderada", 75: "neve forte",
                80: "pancadas leves", 81: "pancadas moderadas", 82: "pancadas fortes",
                95: "trovoadas", 96: "trovoadas com granizo leve", 99: "trovoadas com granizo forte"
            }
            self.send_json(200, {
                "city": ", ".join(x for x in [place.get("name"), place.get("admin1"), place.get("country")] if x),
                "description": descriptions.get(code, "condição não identificada"),
                "temperature": current.get("temperature_2m"),
                "feels_like": current.get("apparent_temperature"),
                "humidity": current.get("relative_humidity_2m"),
                "wind": current.get("wind_speed_10m"),
            })
        except Exception as exc:
            self.send_json(502, {"error": "A consulta do clima falhou. Confira a internet e tente novamente.", "detail": str(exc)})


def main():
    base_path = resource_path(".")
    page = os.path.join(base_path, "windows", "Liman_Code_Windows.html")
    if not os.path.isfile(page):
        raise FileNotFoundError("Não foi possível localizar a interface do Liman Code.")

    # Servir em localhost evita carregar módulos JavaScript por file://.
    handler = partial(LimanRequestHandler, directory=base_path)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    port = server.server_address[1]
    url = f"http://localhost:{port}/windows/Liman_Code_Windows.html"
    try:
        webview.create_window(
            "Liman Code",
            url=url,
            width=1200,
            height=780,
            min_size=(900, 600),
            background_color="#080611",
        )
        webview.start()
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
