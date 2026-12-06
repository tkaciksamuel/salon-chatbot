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