import json
import threading
import urllib.request
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

try:
    import keyring
except ImportError:
    keyring = None

OPENROUTER_URL = "https://openrouter.ai/api/v1"
OPENROUTER_MODEL = "openrouter/free"
KEYRING_SERVICE = "LimanCode"

APP_NAME = "Liman Code"
CONFIG_DIR = Path.home() / ".liman_ai_code"
CONFIG_PATH = CONFIG_DIR / "providers.json"
PREFS_PATH = CONFIG_DIR / "preferences.json"

DEFAULT_PROVIDERS = [
    {"name": "Qwen Coder (principal)", "base_url": "http://localhost:11434/v1", "model": "qwen2.5-coder:1.5b", "enabled": True},
    {"name": "DeepSeek Coder (revisor)", "base_url": "http://localhost:11434/v1", "model": "deepseek-coder:1.3b", "enabled": True},
    {"name": "CodeGemma 2B (opcional)", "base_url": "http://localhost:11434/v1", "model": "codegemma:2b", "enabled": False},
    {"name": "StarCoder2 3B (opcional)", "base_url": "http://localhost:11434/v1", "model": "starcoder2:3b", "enabled": False},
    {"name": "OpenRouter (Gratuito)", "base_url": OPENROUTER_URL, "model": OPENROUTER_MODEL, "enabled": False},
]

THEMES = {
    "Violeta": {"accent": "#8050df", "hover": "#9668ef"},
    "Azul": {"accent": "#3478db", "hover": "#5594ed"},
    "Verde": {"accent": "#239b72", "hover": "#35b88b"},
    "Rosa": {"accent": "#cf4f91", "hover": "#e36eaa"},
    "Laranja": {"accent": "#d98232", "hover": "#ee9a4c"},
    "Claro": {"accent": "#7772d9", "hover": "#928cf0"},
}

BG = "#101018"
PANEL = "#191824"
CARD = "#211f2d"
TEXT = "#f5f1fb"
MUTED = "#aaa3b8"
BORDER = "#302b3d"


class LimanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Liman Code — Windows")
        self.root.geometry("1180x780")
        self.root.minsize(900, 640)
        self.root.configure(bg=BG)
        self.providers = self.load_providers()
        self.preferences = self.load_preferences()
        self.theme_name = self.preferences.get("theme", "Violeta")
        if self.theme_name not in THEMES:
            self.theme_name = "Violeta"
        self.accent = THEMES[self.theme_name]["accent"]
        self.hover = THEMES[self.theme_name]["hover"]
        self.busy = False
        self.provider_rows = []
        self.current_page = "Início"
        self.build_ui()
        self.root.after(700, self.offer_plus)

    def load_providers(self):
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        if CONFIG_PATH.exists():
            try:
                data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    merged = [p.copy() for p in data if isinstance(p, dict)]
                    for item in merged:
                        if item.get("model") == "qwen2.5-coder:1.5b-instruct":
                            item["model"] = "qwen2.5-coder:1.5b"
                    known = {p.get("model") for p in merged}
                    for default in DEFAULT_PROVIDERS:
                        if default["model"] not in known:
                            merged.append(default.copy())
                    return merged
            except Exception:
                pass
        return [p.copy() for p in DEFAULT_PROVIDERS]

    def load_preferences(self):
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        if PREFS_PATH.exists():
            try:
                data = json.loads(PREFS_PATH.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
            except Exception:
                pass
        return {"theme": "Violeta", "plus_offer_seen": False}

    def save_preferences(self):
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        PREFS_PATH.write_text(json.dumps(self.preferences, ensure_ascii=False, indent=2), encoding="utf-8")

    def save_provider_config(self):
        safe = [{k: p.get(k) for k in ("name", "base_url", "model", "enabled")} for p in self.providers]
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        CONFIG_PATH.write_text(json.dumps(safe, ensure_ascii=False, indent=2), encoding="utf-8")

    def button(self, parent, text, command, primary=False, width=None):
        b = tk.Button(parent, text=text, command=command, bg=self.accent if primary else CARD,
                      fg="white", activebackground=self.hover if primary else "#343044",
                      activeforeground="white", relief="flat", bd=0, padx=16, pady=10,
                      cursor="hand2", font=("Segoe UI", 10, "bold" if primary else "normal"))
        if width:
            b.configure(width=width)
        return b

    def label(self, parent, text, size=10, color=TEXT, bold=False, **kwargs):
        return tk.Label(parent, text=text, bg=kwargs.pop("bg", parent.cget("bg")),
                        fg=color, font=("Segoe UI", size, "bold" if bold else "normal"),
                        **kwargs)

    def build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Liman.Horizontal.TProgressbar", troughcolor=CARD, background=self.accent)
        outer = tk.Frame(self.root, bg=BG)
        outer.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(outer, bg="#15131e", width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Frame(self.sidebar, bg="#15131e")
        brand.pack(fill="x", padx=18, pady=(22, 28))
        logo = tk.Label(brand, text="LC", bg="#15131e", fg=self.accent,
                        font=("Segoe UI", 27, "bold"))
        logo.pack(anchor="w")
        self.label(brand, "LIMAN CODE", 13, TEXT, True, bg="#15131e").pack(anchor="w")
        self.label(brand, "SEU ESPAÇO DE PROGRAMAÇÃO", 7, MUTED, bg="#15131e").pack(anchor="w", pady=(3, 0))

        self.nav_buttons = {}
        for name, glyph in [("Início", "⌂"), ("Criar", "+"), ("Provedores de IA", "✦"),
                            ("Aparência", "◐"), ("Planos", "◇")]:
            b = tk.Button(self.sidebar, text=f"  {glyph}    {name}", anchor="w",
                          command=lambda n=name: self.show_page(n), bg="#15131e",
                          fg=TEXT, activebackground=CARD, activeforeground="white",
                          relief="flat", bd=0, padx=18, pady=13, cursor="hand2",
                          font=("Segoe UI", 10))
            b.pack(fill="x", padx=10, pady=2)
            self.nav_buttons[name] = b

        self.label(self.sidebar, "GRÁTIS PARA COMEÇAR", 8, "#a99dbd", True,
                   bg="#15131e").pack(side="bottom", anchor="w", padx=20, pady=18)

        self.main = tk.Frame(outer, bg=BG)
        self.main.pack(side="left", fill="both", expand=True)
        header = tk.Frame(self.main, bg=PANEL, height=66)
        header.pack(fill="x")
        header.pack_propagate(False)
        self.header_title = self.label(header, "Bem-vindo ao Liman Code", 15, TEXT, True, bg=PANEL)
        self.header_title.pack(side="left", padx=25)
        self.status = self.label(header, "● Pronto", 9, "#8ed7a2", bg=PANEL)
        self.status.pack(side="right", padx=24)

        self.content = tk.Frame(self.main, bg=BG)
        self.content.pack(fill="both", expand=True, padx=26, pady=24)
        self.show_page("Início")

    def clear_content(self):
        for child in self.content.winfo_children():
            child.destroy()

    def show_page(self, page):
        self.current_page = page
        self.clear_content()
        self.header_title.config(text=page if page != "Início" else "Bem-vindo ao Liman Code")
        for name, button in self.nav_buttons.items():
            button.configure(bg=CARD if name == page else "#15131e",
                             fg="white" if name == page else MUTED)
        if page == "Início":
            self.build_home()
        elif page == "Criar":
            self.build_work_page()
        elif page == "Provedores de IA":
            self.build_provider_page()
        elif page == "Aparência":
            self.build_appearance_page()
        elif page == "Planos":
            self.build_plans_page()

    def card(self, parent, padx=18, pady=16):
        return tk.Frame(parent, bg=CARD, padx=padx, pady=pady,
                        highlightthickness=1, highlightbackground=BORDER)

    def build_home(self):
        hero = tk.Frame(self.content, bg="#1d1830", padx=28, pady=25)
        hero.pack(fill="x", pady=(0, 18))
        self.label(hero, "OLÁ! VAMOS CRIAR ALGO INCRÍVEL?", 9, "#c6a9ff", True,
                   bg="#1d1830").pack(anchor="w")
        self.label(hero, "Sua próxima ideia começa aqui.", 24, TEXT, True,
                   bg="#1d1830").pack(anchor="w", pady=(8, 5))
        self.label(hero, "Programe, experimente e aprenda com a ajuda das suas IAs.", 10,
                   MUTED, bg="#1d1830").pack(anchor="w")
        self.button(hero, "＋  Criar projeto", lambda: self.show_page("Criar"), True).pack(anchor="w", pady=(18, 0))

        self.label(self.content, "Acesso rápido", 14, TEXT, True).pack(anchor="w", pady=(4, 12))
        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="x")
        quick = [
            ("＋", "Criar", "Comece um novo projeto", "Criar"),
            ("✦", "Provedores de IA", "Conecte seus modelos", "Provedores de IA"),
            ("◐", "Personalizar", "Mude a cor do aplicativo", "Aparência"),
        ]
        for glyph, title, desc, target in quick:
            c = self.card(row, 16, 18)
            c.pack(side="left", fill="both", expand=True, padx=(0, 10))
            self.label(c, glyph, 21, self.accent, True, bg=CARD).pack(anchor="w")
            self.label(c, title, 11, TEXT, True, bg=CARD).pack(anchor="w", pady=(8, 3))
            self.label(c, desc, 9, MUTED, bg=CARD).pack(anchor="w")
            self.button(c, "Abrir", lambda t=target: self.show_page(t)).pack(anchor="w", pady=(14, 0))

        info = self.card(self.content, 18, 14)
        info.pack(fill="x", pady=(18, 0))
        self.label(info, "Seu espaço, suas escolhas", 11, TEXT, True, bg=CARD).pack(anchor="w")
        self.label(info, "Trocar a cor do Liman Code e usar as configurações básicas continuará sendo gratuito.",
                   9, MUTED, bg=CARD, wraplength=760, justify="left").pack(anchor="w", pady=(5, 0))

    def build_work_page(self):
        self.label(self.content, "O que vamos construir?", 19, TEXT, True).pack(anchor="w", pady=(0, 8))
        self.label(self.content, "Descreva sua ideia e escolha a linguagem, se já souber.", 9, MUTED).pack(anchor="w", pady=(0, 12))
        self.prompt = tk.Text(self.content, height=8, bg=CARD, fg=TEXT, insertbackground="white",
                              relief="flat", wrap="word", font=("Segoe UI", 11), padx=14, pady=12,
                              highlightthickness=1, highlightbackground=BORDER)
        self.prompt.pack(fill="x", pady=(0, 12))
        self.prompt.insert("1.0", "Exemplo: Crie uma calculadora em Python com uma interface simples...")
        controls = tk.Frame(self.content, bg=BG)
        controls.pack(fill="x", pady=(0, 14))
        self.start_btn = self.button(controls, "Começar projeto", self.start_project, True)
        self.start_btn.pack(side="left")
        self.button(controls, "Limpar resultado", self.clear_output).pack(side="left", padx=8)
        self.output = tk.Text(self.content, bg="#15141e", fg="#e9e4f2", insertbackground="white",
                              relief="flat", wrap="word", font=("Consolas", 10), padx=14, pady=14,
                              highlightthickness=1, highlightbackground=BORDER)
        self.output.pack(fill="both", expand=True)
        self.output.insert("1.0", "O resultado das IAs aparecerá aqui.\n\nConfigure pelo menos um provedor em 'Provedores de IA'.")
        self.output.configure(state="disabled")

    def build_provider_page(self):
        self.label(self.content, "Conecte suas IAs", 19, TEXT, True).pack(anchor="w")
        self.label(self.content, "Ollama funciona localmente. O OpenRouter conecta modelos online e usa sua chave API.",
                   9, MUTED, wraplength=800, justify="left").pack(anchor="w", pady=(5, 14))
        note = tk.Frame(self.content, bg="#211b30", padx=14, pady=12)
        note.pack(fill="x", pady=(0, 12))
        self.label(note, "DICA", 8, "#c6a9ff", True, bg="#211b30").pack(anchor="w")
        self.label(note, "Com 8 GB de RAM, mantenha poucos modelos ativos para evitar lentidão. Modelos locais não precisam de chave API.",
                   9, TEXT, bg="#211b30", wraplength=800, justify="left").pack(anchor="w", pady=(4, 0))
        self.provider_rows = []
        for provider in self.providers:
            card = self.card(self.content, 12, 10)
            card.pack(fill="x", pady=4)
            enabled = tk.BooleanVar(value=provider.get("enabled", False))
            tk.Checkbutton(card, text="Ativar", variable=enabled, bg=CARD, fg=TEXT,
                           selectcolor=self.accent, activebackground=CARD, activeforeground=TEXT,
                           font=("Segoe UI", 9)).grid(row=0, column=0, rowspan=2, padx=(0, 8))
            entries = {}
            fields = [("name", "Nome", 22), ("base_url", "Endereço", 38), ("model", "Modelo", 25)]
            for col, (key, title, width) in enumerate(fields, start=1):
                self.label(card, title, 8, "#c6a9ff", bg=CARD).grid(row=0, column=col, sticky="w", padx=5)
                entry = tk.Entry(card, width=width, bg="#302c3d", fg=TEXT, insertbackground="white",
                                 relief="flat", font=("Segoe UI", 9))
                entry.insert(0, provider.get(key, ""))
                entry.grid(row=1, column=col, padx=5, pady=(4, 0), sticky="ew")
                entries[key] = entry
            if provider.get("base_url") == OPENROUTER_URL or "openrouter" in provider.get("name", "").lower():
                self.label(card, "Chave API (armazenada com segurança no Windows)", 8, "#c6a9ff", bg=CARD).grid(row=2, column=1, columnspan=2, sticky="w", padx=5, pady=(8, 0))
                key_entry = tk.Entry(card, width=48, bg="#302c3d", fg=TEXT, insertbackground="white",
                                     relief="flat", font=("Segoe UI", 9), show="•")
                key_entry.grid(row=3, column=1, columnspan=2, padx=5, pady=(4, 0), sticky="ew")
                entries["api_key"] = key_entry
                self.label(card, "Deixe vazio para manter a chave já salva.", 8, MUTED, bg=CARD).grid(row=4, column=1, columnspan=2, sticky="w", padx=5, pady=(3, 0))
            card.grid_columnconfigure(2, weight=2)
            self.provider_rows.append((enabled, entries))
        actions = tk.Frame(self.content, bg=BG)
        actions.pack(fill="x", pady=12)
        self.button(actions, "Salvar provedores", self.save_providers, True).pack(side="left")
        self.button(actions, "Adicionar provedor", self.add_provider).pack(side="left", padx=8)

    def add_provider(self):
        self.providers.append({"name": "Novo modelo local", "base_url": "http://localhost:11434/v1",
                               "model": "nome-do-modelo", "enabled": False})
        self.show_page("Provedores de IA")

    def save_providers(self):
        updated = []
        for enabled, entries in self.provider_rows:
            item = {key: entry.get().strip() for key, entry in entries.items() if key != "api_key"}
            item["enabled"] = enabled.get()
            api_key = entries.get("api_key").get().strip() if entries.get("api_key") else ""
            if api_key:
                if keyring is None:
                    messagebox.showerror("Proteção da chave", "O armazenamento seguro não está instalado. Atualize o Liman Code antes de salvar a chave.")
                    return
                try:
                    keyring.set_password(KEYRING_SERVICE, "openrouter", api_key)
                except Exception as exc:
                    messagebox.showerror("Proteção da chave", f"Não foi possível guardar a chave com segurança: {exc}")
                    return
            if item["name"] and item["base_url"] and item["model"]:
                updated.append(item)
        self.providers = updated
        self.save_provider_config()
        self.status.config(text="● Provedores salvos", fg="#8ed7a2")
        messagebox.showinfo("Liman Code", "Configurações salvas. A chave OpenRouter fica no armazenamento seguro do Windows, separada do arquivo de configuração.")

    def build_appearance_page(self):
        self.label(self.content, "Personalize seu Liman Code", 19, TEXT, True).pack(anchor="w")
        self.label(self.content, "Escolha sua cor favorita. Essa função é gratuita para todos.", 9, MUTED).pack(anchor="w", pady=(5, 18))
        for name, values in THEMES.items():
            row = tk.Frame(self.content, bg=CARD, padx=14, pady=12)
            row.pack(fill="x", pady=5)
            swatch = tk.Frame(row, bg=values["accent"], width=30, height=30)
            swatch.pack(side="left", padx=(0, 12))
            swatch.pack_propagate(False)
            self.label(row, name, 10, TEXT, True, bg=CARD).pack(side="left")
            chosen = "  ✓ Atual" if name == self.theme_name else ""
            self.label(row, chosen, 9, "#a9e5b4", bg=CARD).pack(side="left", padx=8)
            self.button(row, "Usar esta cor", lambda n=name: self.set_theme(n)).pack(side="right")

    def set_theme(self, name):
        self.theme_name = name
        self.accent = THEMES[name]["accent"]
        self.hover = THEMES[name]["hover"]
        self.preferences["theme"] = name
        self.save_preferences()
        self.show_page("Aparência")

    def build_plans_page(self):
        self.label(self.content, "Escolha como quer usar o Liman Code", 19, TEXT, True).pack(anchor="w")
        self.label(self.content, "Você pode continuar no plano gratuito. Assinar é opcional.", 9, MUTED).pack(anchor="w", pady=(5, 18))
        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="x")
        plans = [
            ("GRÁTIS", "R$ 0", "100 créditos por dia", ["Criar projetos", "Configurações básicas", "Todas as cores do aplicativo"], "Plano para começar"),
            ("PLUS", "R$ 29,90", "10.000 créditos", ["Mais créditos para conversar com as IAs", "Personalização gratuita", "Ferramentas do plano Plus"], "Conhecer o Plus"),
            ("PRO", "R$ 19,90", "1.000 créditos", ["Plano para quem quer experimentar recursos Pro", "Personalização gratuita", "Ferramentas do plano Pro"], "Conhecer o Pro"),
        ]
        for name, price, credits, features, action in plans:
            c = self.card(row, 14, 16)
            c.pack(side="left", fill="both", expand=True, padx=(0, 9))
            self.label(c, name, 10, self.accent, True, bg=CARD).pack(anchor="w")
            self.label(c, price, 20, TEXT, True, bg=CARD).pack(anchor="w", pady=(8, 2))
            self.label(c, credits, 9, MUTED, bg=CARD).pack(anchor="w")
            tk.Frame(c, bg=BORDER, height=1).pack(fill="x", pady=13)
            for feature in features:
                self.label(c, "✓  " + feature, 8, TEXT, bg=CARD, wraplength=190, justify="left").pack(anchor="w", pady=4)
            self.button(c, action, lambda p=name: self.plan_notice(p), name == "PLUS").pack(fill="x", pady=(16, 0))
        note = self.card(self.content, 14, 12)
        note.pack(fill="x", pady=(18, 0))
        self.label(note, "Compras ainda não estão disponíveis", 10, TEXT, True, bg=CARD).pack(anchor="w")
        self.label(note, "Estes valores e limites são uma prévia da proposta. O Liman Code ainda não processa pagamentos nem controla créditos de assinatura.",
                   9, MUTED, bg=CARD, wraplength=800, justify="left").pack(anchor="w", pady=(4, 0))
        self.button(note, "Testar conexão com Liman Codes Security", self.test_security_connection, True).pack(anchor="w", pady=(12, 0))

    def test_security_connection(self):
        url = "http://127.0.0.1:8000/health"
        try:
            with urllib.request.urlopen(url, timeout=3) as response:
                data = json.loads(response.read().decode("utf-8"))
            if data.get("status") == "online":
                messagebox.showinfo("Liman Codes Security", "Conexão local estabelecida!\n\nServiço: " + data.get("service", "Liman Codes Security") + "\nStatus: ONLINE\n\nEste teste não resgata códigos nem ativa planos.")
            else:
                messagebox.showwarning("Liman Codes Security", "O servidor respondeu, mas não confirmou o status online.")
        except Exception as exc:
            messagebox.showerror("Liman Codes Security", "Não foi possível conectar ao servidor local.\n\nConfirme se o CMD do servidor continua aberto.\n\nDetalhe: " + str(exc))

    def plan_notice(self, plan):
        messagebox.showinfo("Plano " + plan, "A tela dos planos está em prévia. Nenhuma cobrança será feita nesta versão.")

    def offer_plus(self):
        if self.preferences.get("plus_offer_seen"):
            return
        self.preferences["plus_offer_seen"] = True
        self.save_preferences()
        answer = messagebox.askyesno("Liman Code", "Quer conhecer o plano Plus?\n\nVocê também pode continuar usando o plano Grátis.")
        if answer:
            self.show_page("Planos")

    def write_output(self, text, clear=False):
        self.output.configure(state="normal")
        if clear:
            self.output.delete("1.0", "end")
        self.output.insert("end", text)
        self.output.see("end")
        self.output.configure(state="disabled")

    def clear_output(self):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")

    def start_project(self):
        if self.busy:
            return
        prompt = self.prompt.get("1.0", "end").strip()
        if not prompt or prompt.startswith("Exemplo:"):
            messagebox.showwarning("Falta a descrição", "Escreva o que deseja criar primeiro.")
            return
        if OpenAI is None:
            messagebox.showerror("Dependência ausente", "A biblioteca de conexão não está instalada. Reinstale o Liman Code ou peça ajuda ao suporte.")
            return
        active = [p for p in self.providers if p.get("enabled")]
        if not active:
            messagebox.showwarning("Nenhuma IA ativa", "Ative e salve pelo menos um provedor na tela Provedores de IA.")
            self.show_page("Provedores de IA")
            return
        self.busy = True
        self.start_btn.configure(state="disabled")
        self.status.config(text="● Trabalhando...", fg="#ffd27d")
        self.write_output("\n=== NOVO PROJETO ===\n", clear=True)
        threading.Thread(target=self.run_agents, args=(prompt, active), daemon=True).start()

    def run_agents(self, prompt, providers):
        errors = []
        result = None
        used = None
        for provider in providers:
            try:
                if provider["base_url"].rstrip("/") == OPENROUTER_URL:
                    if keyring is None:
                        raise RuntimeError("Armazenamento seguro de chaves não está disponível. Atualize o Liman Code.")
                    api_key = keyring.get_password(KEYRING_SERVICE, "openrouter")
                    if not api_key:
                        raise RuntimeError("Informe sua chave API na tela Provedores de IA e salve.")
                else:
                    api_key = "ollama"
                client = OpenAI(api_key=api_key, base_url=provider["base_url"])
                response = client.chat.completions.create(
                    model=provider["model"],
                    messages=[
                        {"role": "system", "content": "Você é um engenheiro de software experiente. Planeje e implemente a solução. Seja claro, entregue código completo e instruções de execução."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3
                )
                result = response.choices[0].message.content or ""
                used = provider["name"]
                break
            except Exception as exc:
                errors.append(f"{provider['name']}: {exc}")
        if result is None:
            self.root.after(0, self.finish, "Nenhuma IA conseguiu responder.\n\n" + "\n".join(errors), False)
            return
        review = "\n\n=== REVISÃO ===\n"
        for reviewer in providers:
            if reviewer["name"] == used:
                continue
            try:
                if reviewer["base_url"].rstrip("/") == OPENROUTER_URL:
                    if keyring is None:
                        raise RuntimeError("Armazenamento seguro de chaves não está disponível.")
                    review_key = keyring.get_password(KEYRING_SERVICE, "openrouter")
                    if not review_key:
                        raise RuntimeError("Chave OpenRouter não configurada.")
                else:
                    review_key = "ollama"
                client = OpenAI(api_key=review_key, base_url=reviewer["base_url"])
                response = client.chat.completions.create(
                    model=reviewer["model"],
                    messages=[
                        {"role": "system", "content": "Revise a solução como revisor de código. Aponte erros, riscos e melhorias concretas. Não diga que executou testes se não executou."},
                        {"role": "user", "content": "Pedido original:\n" + prompt + "\n\nSolução proposta:\n" + result}
                    ],
                    temperature=0.2
                )
                review += f"Revisor: {reviewer['name']}\n" + (response.choices[0].message.content or "") + "\n"
                break
            except Exception as exc:
                review += f"{reviewer['name']} não conseguiu revisar: {exc}\n"
        final = f"IA principal: {used}\n\n=== SOLUÇÃO ===\n{result}{review}"
        if errors:
            final += "\n\n=== TENTATIVAS ANTERIORES ===\n" + "\n".join(errors)
        self.root.after(0, self.finish, final, True)

    def finish(self, result, success):
        self.write_output(result)
        self.busy = False
        self.start_btn.configure(state="normal")
        self.status.config(text="● Concluído" if success else "● Falha",
                           fg="#8ed7a2" if success else "#ff8b8b")


if __name__ == "__main__":
    root = tk.Tk()
    app = LimanApp(root)
    root.mainloop()
