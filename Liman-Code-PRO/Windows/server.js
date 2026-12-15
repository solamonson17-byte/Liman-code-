import "dotenv/config";
import express from "express";
import OpenAI from "openai";
import path from "node:path";
import { fileURLToPath } from "node:url";

const app = express();
const port = Number(process.env.PORT || 3000);
const apiKey = process.env.OPENAI_API_KEY;
const __dirname = path.dirname(fileURLToPath(import.meta.url));

app.use(express.json({ limit: "64kb" }));
app.use(express.static(__dirname));

app.post("/api/chat", async (req, res) => {
  if (!apiKey) return res.status(503).json({ error: "O servidor ainda não foi configurado com a chave de IA." });
  const messages = Array.isArray(req.body?.messages) ? req.body.messages.slice(-16) : [];
  const safeMessages = messages
    .filter(m => m && ["user", "assistant"].includes(m.role) && typeof m.content === "string")
    .map(m => ({ role: m.role, content: m.content.slice(0, 5000) }));
  if (!safeMessages.length || !safeMessages.some(m => m.role === "user")) {
    return res.status(400).json({ error: "Envie uma mensagem para a Liman AI." });
  }
  try {
    const client = new OpenAI({ apiKey });
    const response = await client.responses.create({
      model: process.env.OPENAI_MODEL || "gpt-4.1-mini",
      instructions: "Você é a Liman AI, assistente do Liman Code PRO. Responda em português brasileiro, com clareza e educação. Ajude com perguntas gerais, explicações e programação. Para perguntas sobre clima, notícias, acontecimentos atuais, horários ou informações que mudam, use a pesquisa na web e informe quando não encontrar dados confiáveis. Nunca invente previsões, notícias, fontes ou resultados. Se criar código, explique onde colocá-lo e como executar. Não afirme que executou ações que apenas descreveu.",
      tools: [{ type: "web_search" }],
      input: safeMessages
    });
    res.json({ answer: response.output_text || "Não consegui formular uma resposta desta vez." });
  } catch (error) {
    console.error("Erro na API de IA:", error?.message || error);
    res.status(500).json({ error: "Não consegui acessar a IA agora. Verifique a chave e tente novamente." });
  }
});

app.listen(port, () => console.log(`Liman Code PRO aberto em http://localhost:${port}`));
