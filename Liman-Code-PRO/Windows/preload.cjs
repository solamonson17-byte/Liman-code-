const { contextBridge, ipcRenderer } = require("electron");
contextBridge.exposeInMainWorld("limanDesktop", {
  chat: (messages) => ipcRenderer.invoke("liman:chat", messages),
  isDesktop: true
});
