const API_URL = window.location.origin;

const chat = document.getElementById("chat");
const form = document.getElementById("chat-form");
const question = document.getElementById("question");
const send = document.getElementById("send");
const clear = document.getElementById("clear");
const status = document.getElementById("status");

async function checkHealth() {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (!response.ok) throw new Error("Unavailable");

        const data = await response.json();

        status.textContent = (data.status === "ok")
            ? "Online" : "Not ready";

        status.className = (data.status === "ok")
            ? "online" : "offline";
    } catch {
        status.textContent = "Offline";
        status.className = "offline";
    }
}

function addMessage(text, type, latency = null) {
    const message = document.createElement("div");

    message.className = `message ${type}`;
    message.textContent = text;

    if (latency !== null) {
        const info = document.createElement("span");
        info.className = "latency";
        info.textContent = `${latency} ms | CPU`;
        message.appendChild(info);
    }

    chat.appendChild(message);
    chat.scrollTop = chat.scrollHeight;

    return message;
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const text = question.value.trim();

    if (!text || send.disabled) return;

    addMessage(text, "user");

    question.value = "";
    send.disabled = true;
    clear.disabled = true;
    send.textContent = "Thinking...";

    const loading = addMessage(
        "Generating response...", "assistant"
    );

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: text,
                max_new_tokens: Number(
                    document.getElementById("tokens").value
                ),
                temperature: Number(
                    document.getElementById("temperature").value
                ),
                seed: Number(
                    document.getElementById("seed").value
                )
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof data.detail === "string"
                    ? data.detail : "Invalid request"
            );
        }

        loading.remove();

        addMessage(
            data.answer || "No answer generated.",
            "assistant",
            data.latency_ms
        );

    } catch (error) {
        loading.remove();

        addMessage(
            "Error: " + error.message,
            "assistant error"
        );
    } finally {
        send.disabled = false;
        clear.disabled = false;
        send.textContent = "Send";
        question.focus();
        checkHealth();
    }
});

clear.addEventListener("click", () => {
    chat.replaceChildren();
    addMessage("How can I help you?", "assistant");
});

checkHealth();
setInterval(checkHealth, 30000);
