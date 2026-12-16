const scriptUrl = document.currentScript.src;
const widgetUrl = new URL(".", scriptUrl);
const apiUrl = new URL("/chat", scriptUrl);
const SESSION_KEY = "kat_edit_session_id";

function getSessionId() {
    let sessionId = localStorage.getItem(SESSION_KEY);

    if (!sessionId) {
        sessionId = crypto.randomUUID();
        localStorage.setItem(SESSION_KEY, sessionId);
    }

    return sessionId;
}

const sessionId = getSessionId();

// Create host element and Shadow DOM
const chatHost = document.createElement("div");
document.body.appendChild(chatHost);

const shadowRoot = chatHost.attachShadow({ mode: "open" });

// Load widget stylesheet
const stylesheet = document.createElement("link");
stylesheet.rel = "stylesheet";
stylesheet.href = new URL("chatbot.css?v=2", widgetUrl).href;
shadowRoot.appendChild(stylesheet);

// Create chat widget
const chatWidget = document.createElement("div");
chatWidget.id = "chat-widget";

chatWidget.innerHTML = `
    <section id="chat-window" aria-labelledby="chat-title" hidden>
        <header id="chat-header">
            <div id="chat-avatar">
                <svg width="26" height="26" viewBox="0 0 24 24"
                     fill="currentColor" aria-hidden="true">
                    <path d="M12 2L15 9L22 12L15 15L12 22L9 15L2 12L9 9Z"/>
                    <path d="M19 1L20 4L23 5L20 6L19 9L18 6L15 5L18 4Z"/>
                </svg>
            </div>

            <div id="chat-header-info">
                <h2 id="chat-title">Kat Edit</h2>
                <span id="chat-status">Virtuálna asistentka</span>
            </div>

            <button id="chat-close" type="button"
                    aria-label="Zavrieť chat">
                &times;
            </button>
        </header>

        <div id="chat-messages" role="log" aria-label="Správy"></div>

        <form id="chat-form">
            <input id="chat-input" type="text"
                   placeholder="Napíšte správu..."
                   aria-label="Správa" required>
            <button type="submit">Odoslať</button>
        </form>
        <div id="chat-disclaimer">
            <p>Odpovede generuje umelá inteligencia a nemusia byť vždy presné.</p>
            <p>Nezadávajte citlivé osobné ani zdravotné údaje.</p>
        </div>
    </section>

    <div id="chat-tooltip">
        <span>Potrebujete poradiť?</span>
        <button id="tooltip-close" type="button"
                aria-label="Zavrieť upozornenie">
            &times;
        </button>
    </div>

    <button id="chat-toggle" type="button"
        aria-controls="chat-window"
        aria-expanded="false"
        aria-label="Otvoriť chat">

    <svg width="30" height="30" viewBox="0 0 24 24"
         fill="currentColor" aria-hidden="true">

        <path d="M12 3C6.48 3 2 6.81 2 11.5
                 C2 14.11 3.39 16.44 5.57 18
                 L5 22L9.5 19.65
                 C10.3 19.88 11.14 20 12 20
                 C17.52 20 22 16.19 22 11.5
                 C22 6.81 17.52 3 12 3Z"/>

        <circle cx="8" cy="11.5" r="1.2" fill="#1B1B1B"/>
        <circle cx="12" cy="11.5" r="1.2" fill="#1B1B1B"/>
        <circle cx="16" cy="11.5" r="1.2" fill="#1B1B1B"/>

    </svg>
    </button>
`;

shadowRoot.appendChild(chatWidget);

const chatTooltip = shadowRoot.getElementById("chat-tooltip");
const tooltipClose = shadowRoot.getElementById("tooltip-close");

tooltipClose.addEventListener("click", () => {
    chatTooltip.hidden = true;
});

const chatToggle = shadowRoot.getElementById("chat-toggle");
const chatWindow = shadowRoot.getElementById("chat-window");
const chatClose = shadowRoot.getElementById("chat-close");

chatToggle.addEventListener("click", () => {
    chatWindow.hidden = !chatWindow.hidden;
    chatTooltip.hidden = true;

    chatToggle.setAttribute("aria-expanded", String(!chatWindow.hidden));
});

chatClose.addEventListener("click", () => {
    chatWindow.hidden = true;
    chatToggle.setAttribute("aria-expanded", "false");
});

const chatForm = shadowRoot.getElementById("chat-form");
const chatInput = shadowRoot.getElementById("chat-input");
const chatMessages = shadowRoot.getElementById("chat-messages");

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = chatInput.value.trim();
    if (!message) return;

    const sendButton = chatForm.querySelector("button");

    addMessage(message, "user");

    chatInput.value = "";
    chatInput.disabled = true;
    sendButton.disabled = true;

    const indicator = showTypingIndicator();

    try {
        const reply = await getAssistantReply(message);
        addMessage(reply, "assistant");
    } catch (error) {
        console.error("Chat request failed:", error);

        addMessage(
            "Nastala chyba pri komunikácii so serverom. Skúste to prosím znova.",
            "assistant"
        );
    } finally {
        indicator.remove();

        chatInput.disabled = false;
        sendButton.disabled = false;
        chatInput.focus();
    }
});

function formatLinks(text) {
    const fragment = document.createDocumentFragment();

    const linkPattern =
        /\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)|(https?:\/\/[^\s<>"']+)/gi;

    let lastIndex = 0;

    for (const match of text.matchAll(linkPattern)) {
        const beforeLink = text.slice(lastIndex, match.index);
        fragment.append(beforeLink);

        const link = document.createElement("a");

        const url = match[2] || match[3];
        const label = match[1] || url;

        let destination;

        try {
            destination = new URL(url);
        } catch {
            fragment.append(match[0]);
            lastIndex = match.index + match[0].length;
            continue;
        }

        if (destination.protocol === "https:" &&
            ["katedit.eu", "www.katedit.eu"].includes(destination.hostname)) {

            link.href = destination.href;
            link.textContent = label;
            link.target = "_blank";
            link.rel = "noopener noreferrer";

            fragment.append(link);
        } else {
            fragment.append(match[0]);
        }

        lastIndex = match.index + match[0].length;
    }

    fragment.append(text.slice(lastIndex));

    return fragment;
}

function addMessage(content, sender) {
    const messageGroup = document.createElement("div");
    messageGroup.classList.add("message-group", sender);

    const bubble = document.createElement("div");
    bubble.classList.add("message-bubble");
    if (sender === "assistant" && typeof content === "string") {
        bubble.append(formatLinks(content));
    } else {
        bubble.append(content);
    }

    const timestamp = document.createElement("time");
    const now = new Date();

    timestamp.dateTime = now.toISOString();
    timestamp.textContent = now.toLocaleTimeString("sk-SK", {
        hour: "2-digit",
        minute: "2-digit"
    });

    messageGroup.append(bubble, timestamp);
    chatMessages.appendChild(messageGroup);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function showTypingIndicator() {
    const indicator = document.createElement("div");
    indicator.id = "typing-indicator";
    indicator.classList.add("message-group", "assistant");

    indicator.innerHTML = `
        <div class="message-bubble typing-dots"
             role="status" aria-label="Asistentka píše">
            <span></span>
            <span></span>
            <span></span>
        </div>
    `;

    chatMessages.appendChild(indicator);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return indicator;
}

async function getAssistantReply(message) {
    const response = await fetch(apiUrl, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            session_id: sessionId,
            message: message
        })
    });

    if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
    }

    const data = await response.json();

    return data.reply;
}

addMessage(
    "Dobrý deň! Som virtuálna asistentka salónu Kat Edit. Ako Vám môžem pomôcť?",
    "assistant"
);