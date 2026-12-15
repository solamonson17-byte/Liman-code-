import { app, BrowserWindow, ipcMain, shell } from "electron";
import OpenAI from "openai";
import path from "node:path";
import { fileURLToPath } from "node:url";
import dotenv from "dotenv";
const here = path.dirname(fileURLToPath(import.meta.url));
dotenv.config({ path: path.join(here, ".env") });
function createWindow() {
  const win = new BrowserWindow({
    width: 1280, height: 820, minWidth: 900, minHeight: 620,
    title: "Liman Code PRO", backgroundColor: "#050814", autoHideMenuBar: true,
    webPreferences: { preload: path.join(here, "preload.cjs"), contextIsolation: true, nodeIntegration: false, sandbox: true }
  });
  win.loadFile(path.join(here, "index.html"));
  win.webContents.setWindowOpenHandler(({ url }) => { if (url.startsWith("https://")) shell.openExternal(url); return { action: "deny" }; });
}
ipcMain.handle("liman:chat", async (_event, incoming) => {
  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) return { ok: false, error: "A chave da API ainda não foi configurada no arquivo .env." };
  const messages = Array.isArray(incoming) ? incoming.slice(-16) : [];
  const safeMessages = messages.filter(m => m && ["user","assistant"].includes(m.role) && typeof m.content === "string").map(m => ({role:m.role,content:m.content.slice(0,5000)}));
  if (!safeMessages.length || !safeMessages.some(m => m.role === "user")) return {ok:false,error:"Digite uma mensagem antes de enviar."};
  try {
    const client = new OpenAI({apiKey});
    const response = await client.responses.create({
      model: process.env.OPENAI_MODEL || "gpt-4.1-mini",
      instructions: "Você é a Liman AI, assistente do Liman Code PRO. Responda em português brasileiro, com clareza e educação. Ajude com perguntas gerais, explicações e programação. Para informações atuais, use a pesquisa na web. Nunca invente informações. Ao criar código, explique onde colocá-lo e como executar.",
      tools: [{type:"web_search"}], input: safeMessages
    });
    return {ok:true,answer:response.output_text || "Não consegui formular uma resposta desta vez."};
  } catch (error) {
    console.error("Erro na Liman AI:",error?.message || error);
    return {ok:false,error:"Não consegui acessar a IA. Confira a conexão e a configuração da API."};
  }
});
app.whenReady().then(()=>{createWindow();app.on("activate",()=>{if(BrowserWindow.getAllWindows().length===0)createWindow();});});
app.on("window-all-closed",()=>{if(process.platform!=="darwin")app.quit();});
