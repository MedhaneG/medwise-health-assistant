const form = document.getElementById("chat-form");
const input = document.getElementById("input");
const messages = document.getElementById("messages");
let conversationId = null;

function addMessage(text, role) {
  const div = document.createElement("div");
  div.className = `msg ${role}`;
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text) return;
  addMessage(text, "user");
  input.value = "";
  try {
    const res = await fetch("/api/chat/", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({ message: text, conversation_id: conversationId }) });
    const data = await res.json();
    conversationId = data.conversation_id;
    addMessage(data.response, "bot");
  } catch { addMessage("Sorry, something went wrong. Please try again.", "bot"); }
});


// Loading state

// Autofocus

// Clear conversation
