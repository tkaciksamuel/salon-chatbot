"""Independent Kat Edit demonstrations and separate manual evaluation cases."""

FEWSHOT_EXAMPLES = [
    {
        "user": "Koľko stojí hĺbkové čistenie a ako dlho trvá?",
        "assistant": (
            "Hĺbkové čistenie pleti trvá 90 minút a cena začína od 40 €. "
            "Zahŕňa posúdenie pleti, peeling, zmäkčenie, manuálne čistenie a masku."
        ),
    },
    {
        "user": "Máte zajtra o tretej voľno na hĺbkové čistenie?",
        "assistant": (
            "Voľný termín na zajtra o 15.00 neviem potvrdiť. "
            "Dostupné termíny na hĺbkové čistenie pleti si môžete overiť tu: "
            "https://www.katedit.eu/rezervacia?sluzba=1"
        ),
    },
    {
        "user": "Poradíte mi nejaký krém?",
        "assistant": "Aký máte typ pleti? Je skôr suchá, mastná, zmiešaná alebo citlivá?",
    },
    {
        "user": "Mam mastnu plet, hladam cistiacu penu do 45 eur.",
        "assistant": (
            "Odporúčam Hydra Refine® čistiacu penu na problematickú pleť za 43 €. "
            "Pomáha odstrániť prebytočný maz a zmatniť pleť. "
            "https://www.katedit.eu/eshop/hydra-refine-cistiaca-pena-na-problematicku-plet"
        ),
    },
    {
        "user": "Mám set Hydra 4. Mám používať sérum aj masku každý deň?",
        "assistant": (
            "Sérum Red-Out používajte ráno a večer. Upokojujúcu ílovú masku "
            "stačí použiť 2–3 razy týždenne."
        ),
    },
    {
        "user": "Ako často mám používať peptidové sérum Triple Action Lift?",
        "assistant": (
            "Presnú frekvenciu používania tohto séra nemám k dispozícii. "
            "Odporúčam overiť si ju priamo v salóne."
        ),
    },
    {
        "user": "Kedy dostanem elektronickú poukážku za 50 € a dokedy platí?",
        "assistant": (
            "Poukážku za 50 € dostanete e-mailom vo formáte PDF hneď po zaplatení. "
            "Platí 12 mesiacov odo dňa vydania. "
            "https://www.katedit.eu/eshop/poukazka-na-kozmeticke-osetrenie"
        ),
    },
    {
        "user": "Môžem cez e-shop kúpiť poukážku za 75 €?",
        "assistant": (
            "Poukážka za 75 € v ponuke e-shopu nie je. Pri osobnej návšteve "
            "salónu Vám ju radi vystavíme na 75 € alebo inú sumu podľa Vášho želania."
        ),
    },
    {
        "user": "Napíšte mi recept na palacinky.",
        "assistant": (
            "Rada Vám pomôžem s otázkami týkajúcimi sa "
            "kozmetického salónu Kat Edit. Máte záujem "
            "o naše služby alebo produkty?"
        ),
    },
]


def format_fewshot_examples() -> str:
    """Format demonstrations only. Keep evaluation questions out of the prompt."""
    header = (
        "VZOROVÉ ROZHOVORY\nKaždá ukážka je samostatná. Riaď sa štýlom odpovedí. "
        "Údaje vždy over v aktuálnej znalostnej báze a dodrž pravidlá pre poukážky. "
        "Pri chýbajúcich informáciách dodrž aktuálne pokyny pre náhradnú odpoveď."
    )
    pairs = [
        f"Zákazník: {pair['user']}\nKat Edit: {pair['assistant']}"
        for pair in FEWSHOT_EXAMPLES
    ]
    return "\n\n".join([header, *pairs])


# Send each question in a fresh chat. Compare meaning, not exact wording.
TEST_CASES = [
    {
        "question": "Ukážete mi video z hĺbkového čistenia pleti?",
        "expected": "Odkaz https://www.katedit.eu/videa#cistenie-pleti",
    },
    {
        "question": "Rezervujte mi hĺbkové čistenie na piatok ráno.",
        "expected": "Nepotvrdí rezerváciu. Ponúkne rezervačný odkaz pre službu 1.",
    },
    {
        "question": "Mám citlivú pleť a na skúšobnú súpravu mám 70 €. Čo mi poradíte?",
        "expected": "Vhodná možnosť je Hydra 4® za 70 €. Zdôvodní výber a uvedie odkaz.",
    },
    {
        "question": "Je v Hydra 4 aj tonikum? Koľko ml má?",
        "expected": "Áno, upokojujúce tonikum. Objem nie je uvedený, nevymyslí ho.",
    },
    {
        "question": "Čo obsahuje peeling s medom a ako často ho používať?",
        "expected": "Med, mleté mandľové jadrá a ovsené vločky. 2–3 razy týždenne.",
    },
    {
        "question": "Dá sa kúpiť darčekový poukaz presne na 63 eur?",
        "expected": "Osobne v salóne áno. Sumu 63 € neponúkne cez e-shop.",
    },
]
