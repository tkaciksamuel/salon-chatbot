function readBasket() {
    const main = document.querySelector("main");
    if (!main) {
        return { status: "unavailable" };
    }

    const rows = [...main.querySelectorAll(".cart-lines .cart-line")];

    if (rows.length === 0) {
        const text = main.textContent;

        if (text.includes("Váš košík je prázdny.")) {
            return { status: "empty", items: [] };
        }

        if (text.includes("Načítavam košík")) {
            return { status: "loading" };
        }

        return { status: "unavailable" };
    }

    const items = rows.map((row) => ({
        name: row.querySelector(".cart-name strong")?.textContent.trim(),
        quantity: Number(row.querySelector(".qty > span")?.textContent),
        unit_price: row.querySelector(".cart-name .muted")?.textContent.trim(),
        line_total: row.querySelector(".cart-total")?.textContent.trim(),
    }));

    const hasIncompleteItem = items.some(({ name, quantity, unit_price, line_total }) =>
        !name || !Number.isInteger(quantity) || quantity < 1 || !unit_price || !line_total
    );

    return hasIncompleteItem
        ? { status: "unavailable" }
        : { status: "ready", items };
}

const chatToggle = document.getElementById("chat-toggle");
const chatWindow = document.getElementById("chat-window");

chatToggle.addEventListener("click", () => {
    chatWindow.hidden = !chatWindow.hidden;
    chatToggle.setAttribute("aria-expanded", String(!chatWindow.hidden));
});

const chatForm = document.getElementById("chat-form");
const chatInput = document.getElementById("chat-input");
const chatMessages = document.getElementById("chat-messages");

chatForm.addEventListener("submit", (event) => {
    event.preventDefault();

    const message = chatInput.value.trim();
    if (!message) return;

    const userMessage = document.createElement("p");
    userMessage.textContent = `Vy: ${message}`;

    const reply = document.createElement("p");

    if (/lash\s+lifting/i.test(message)) {
        const link = document.createElement("a");
        link.href = "https://chat.katedit.sk/sluzby#lash-lifting";
        link.textContent = "Lash lifting – viac a cena";
        reply.append("Kat Edit: Podrobnosti a cenu nájdete tu: ", link);
    } else {
        reply.textContent = "Kat Edit: Skúste sa ma opýtať na lash lifting.";
    }

    chatMessages.append(userMessage, reply);
    chatInput.value = "";
    chatInput.focus();
    chatMessages.scrollTop = chatMessages.scrollHeight;
});