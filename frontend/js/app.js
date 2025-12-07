// Configuração do backend - usa variável de ambiente em produção
const BACKEND_URL = typeof process !== 'undefined' && process.env && process.env.BACKEND_URL 
  ? process.env.BACKEND_URL 
  : "http://127.0.0.1:8000";

const CHAT_ENDPOINT = `${BACKEND_URL}/agent/ask`;
const KNOWLEDGE_ENDPOINT = `${BACKEND_URL}/admin/knowledge`;

document.addEventListener("DOMContentLoaded", () => {
  setupTabs();
  setupConfigPersistence();
  setupChat();
  refreshKnowledgeStats();
});

function setupTabs() {
  const tabs = document.querySelectorAll(".tab");
  const panels = document.querySelectorAll(".panel");

  tabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-tab");
      if (!target) return;
      tabs.forEach((b) => b.classList.remove("tab--active"));
      panels.forEach((p) => p.classList.remove("panel--active"));
      btn.classList.add("tab--active");
      document.getElementById(target)?.classList.add("panel--active");
    });
  });
}

// Configuração persistida
const CONFIG_STORAGE_KEY = "tr4ction_agent_config_v2";

function setupConfigPersistence() {
  const startupInput = document.getElementById("startupInput");
  const founderInput = document.getElementById("founderInput");
  const stepSelect = document.getElementById("stepSelect");

  if (!startupInput || !founderInput || !stepSelect) return;

  try {
    const raw = localStorage.getItem(CONFIG_STORAGE_KEY);
    if (raw) {
      const saved = JSON.parse(raw);
      if (saved.startup) startupInput.value = saved.startup;
      if (saved.founder) founderInput.value = saved.founder;
      if (saved.step) stepSelect.value = saved.step;
    }
  } catch (err) {
    console.warn("Erro ao carregar config:", err);
  }

  function saveConfig() {
    const cfg = {
      startup: startupInput.value.trim(),
      founder: founderInput.value.trim(),
      step: stepSelect.value,
    };
    try {
      localStorage.setItem(CONFIG_STORAGE_KEY, JSON.stringify(cfg));
    } catch (err) {
      console.warn("Erro ao salvar config:", err);
    }
  }

  startupInput.addEventListener("change", saveConfig);
  founderInput.addEventListener("change", saveConfig);
  stepSelect.addEventListener("change", saveConfig);
}

function getCurrentConfig() {
  const startupInput = document.getElementById("startupInput");
  const founderInput = document.getElementById("founderInput");
  const stepSelect = document.getElementById("stepSelect");
  return {
    startup: startupInput ? startupInput.value.trim() : "",
    founder: founderInput ? founderInput.value.trim() : "",
    step: stepSelect ? stepSelect.value : "todas",
  };
}

// Chat
function setupChat() {
  const sendBtn = document.getElementById("sendBtn");
  const chatInput = document.getElementById("chatInput");
  const chatWindow = document.getElementById("chatWindow");

  if (!sendBtn || !chatInput || !chatWindow) return;

  addMessage(
    chatWindow,
    "Olá! Eu sou o TR4CTION Agent V2. Configure sua startup ao lado e faça perguntas sobre a trilha oficial de marketing da FCJ.",
    "agent"
  );

  let isSending = false;
  let typingEl = null;
  let history = [];

  async function handleSend() {
    const text = chatInput.value.trim();
    if (!text || isSending) return;

    const config = getCurrentConfig();

    addMessage(chatWindow, text, "user");
    chatInput.value = "";
    history.push({ role: "user", content: text });

    typingEl = addTypingIndicator(chatWindow);
    isSending = true;
    sendBtn.disabled = true;

    try {
      const payload = {
        startup_id: config.startup || "Startup",
        step: config.step || "todas",
        history: history,
        user_input: text,
      };

      const res = await fetch(CHAT_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!res.ok) throw new Error(`HTTP ${res.status}`);

      const data = await res.json();
      const answer = data.response || "O backend não retornou resposta.";

      removeTypingIndicator(chatWindow, typingEl);
      typingEl = null;
      addMessage(chatWindow, answer, "agent");

      history.push({ role: "assistant", content: answer });
    } catch (err) {
      console.error("Erro ao chamar backend /agent/ask:", err);
      removeTypingIndicator(chatWindow, typingEl);
      typingEl = null;
      addMessage(
        chatWindow,
        "Não consegui falar com o backend. Verifique se o servidor está rodando em http://127.0.0.1:8000.",
        "system"
      );
    } finally {
      isSending = false;
      sendBtn.disabled = false;
    }
  }

  sendBtn.addEventListener("click", handleSend);
  chatInput.addEventListener("keydown", (ev) => {
    if (ev.key === "Enter" && !ev.shiftKey) {
      ev.preventDefault();
      handleSend();
    }
  });
}

function addMessage(container, text, sender = "user") {
  const wrapper = document.createElement("div");
  wrapper.classList.add("chat-msg");
  if (sender === "agent") wrapper.classList.add("msg-agent");
  else if (sender === "system") wrapper.classList.add("msg-system");
  else wrapper.classList.add("msg-user");

  const bubble = document.createElement("div");
  bubble.classList.add("chat-bubble");
  bubble.textContent = text;
  wrapper.appendChild(bubble);
  container.appendChild(wrapper);
  container.scrollTop = container.scrollHeight;
}

function addTypingIndicator(container) {
  const wrapper = document.createElement("div");
  wrapper.classList.add("chat-msg", "msg-agent");
  const bubble = document.createElement("div");
  bubble.classList.add("chat-bubble", "typing");
  bubble.innerHTML = "<span></span><span></span><span></span>";
  wrapper.appendChild(bubble);
  container.appendChild(wrapper);
  container.scrollTop = container.scrollHeight;
  return wrapper;
}

function removeTypingIndicator(container, el) {
  if (el && container.contains(el)) {
    container.removeChild(el);
    container.scrollTop = container.scrollHeight;
  }
}

// Knowledge status
async function refreshKnowledgeStats() {
  const docsEl = document.getElementById("statsDocs");
  const stepsEl = document.getElementById("statsLoaded");
  if (!docsEl || !stepsEl) return;

  try {
    const res = await fetch(KNOWLEDGE_ENDPOINT);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    docsEl.textContent = `Documentos: ${data.docs ?? "–"}`;
    const steps =
      data.steps && data.steps.length
        ? data.steps.join(", ")
        : "nenhuma etapa cadastrada";
    stepsEl.textContent = `Etapas: ${steps}`;
  } catch (err) {
    console.error("Erro ao buscar /admin/knowledge:", err);
    docsEl.textContent = "Documentos: erro ao carregar";
    stepsEl.textContent = "Etapas: erro ao carregar";
  }
}
