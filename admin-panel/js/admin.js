// Configuração do backend - usa variável de ambiente em produção
const BACKEND_URL = typeof process !== 'undefined' && process.env && process.env.BACKEND_URL 
  ? process.env.BACKEND_URL 
  : "http://127.0.0.1:8000";

const LOGIN_ENDPOINT = `${BACKEND_URL}/auth/login`;
const UPLOAD_ENDPOINT = `${BACKEND_URL}/admin/upload-materials`;
const KNOWLEDGE_ENDPOINT = `${BACKEND_URL}/admin/knowledge`;

let accessToken = null;

document.addEventListener("DOMContentLoaded", () => {
  const loginBtn = document.getElementById("loginBtn");
  const uploadBtn = document.getElementById("uploadBtn");
  const refreshBtn = document.getElementById("refreshBtn");

  if (loginBtn) loginBtn.addEventListener("click", handleLogin);
  if (uploadBtn) uploadBtn.addEventListener("click", handleUpload);
  if (refreshBtn) refreshBtn.addEventListener("click", refreshStatus);
});

async function handleLogin() {
  const username = document.getElementById("username").value.trim();
  const password = document.getElementById("password").value.trim();
  const statusEl = document.getElementById("loginStatus");

  statusEl.textContent = "Autenticando...";
  try {
    const res = await fetch(LOGIN_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    accessToken = data.access_token;
    statusEl.textContent = "Login realizado com sucesso.";
  } catch (err) {
    console.error("Erro no login:", err);
    accessToken = null;
    statusEl.textContent = "Erro ao autenticar. Verifique usuário e senha.";
  }
}

async function handleUpload() {
  const fileInput = document.getElementById("fileInput");
  const statusEl = document.getElementById("uploadStatus");

  if (!accessToken) {
    statusEl.textContent = "Faça login primeiro.";
    return;
  }

  if (!fileInput.files.length) {
    statusEl.textContent = "Selecione pelo menos um arquivo.";
    return;
  }

  const formData = new FormData();
  Array.from(fileInput.files).forEach((file) => {
    formData.append("files", file);
  });

  statusEl.textContent = "Enviando arquivos...";

  try {
    const res = await fetch(UPLOAD_ENDPOINT, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
      body: formData,
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    statusEl.textContent = `Upload concluído. Arquivos salvos: ${data.saved}.`;
  } catch (err) {
    console.error("Erro no upload:", err);
    statusEl.textContent =
      "Erro ao enviar arquivos. Verifique o backend e tente novamente.";
  }
}

async function refreshStatus() {
  const box = document.getElementById("statusBox");
  box.textContent = "Consultando backend...";

  try {
    const res = await fetch(KNOWLEDGE_ENDPOINT);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    box.textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    console.error("Erro ao consultar status:", err);
    box.textContent = "Erro ao consultar status da base.";
  }
}
