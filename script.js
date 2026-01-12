const chat = document.getElementById("chat");
const input = document.getElementById("input");
const userId = "demo-user-001";

function addMessage(text, cls) {
  const div = document.createElement("div");
  div.className = `message ${cls}`;
  div.innerText = text;
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

function quickSend(text) {
  input.value = text;
  send();
}

async function send() {
  const msg = input.value.trim();
  if (!msg) return;

  // remove intro on first message
  const intro = document.querySelector(".intro");
  if (intro) intro.remove();

  addMessage(msg, "user");
  input.value = "";

  const res = await fetch("http://localhost:8000/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      user_id: userId,
      message: msg
    })
  });

  const data = await res.json();
  addMessage(data.reply, "bot");
}
