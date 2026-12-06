from dotenv import load_dotenv
from openai import OpenAI

from openai_chat_client import OpenAIChatClient

from knowledge_base import KnowledgeBase

load_dotenv()

client = OpenAI()

# Before creating chat_client:
knowledge_base = KnowledgeBase()
contact = knowledge_base.contact
salon_data = knowledge_base.as_prompt_text()

fallback_message = (
    "Túto informáciu nemám k dispozícii. "
    "Môžete sa obrátiť priamo na majiteľku salónu "
    f"na čísle {contact['phone']} alebo e-mailom na {contact['email']}."
)

chat_client = OpenAIChatClient(
    client=client,
    model="gpt-6-luna",
    instructions=(
        "Si asistent kozmetického salónu Kat Edit. Odpovedaj stručne po slovensky. "
        "Pri otázkach o službách používaj údaje uvedené nižšie. "
        "Ceny služieb uvádzaj ako orientačné ceny od uvedenej sumy. "
        "Pri otázkach o darčekových poukážkach použi údaje z položky vouchers. "
        "Cenu poukážky uvádzaj podľa price_eur ako pevnú cenu. "
        "Pri otázke na kúpu poukážky uveď príslušný odkaz product_url. "
        "Pri otázkach na kontakt, adresu alebo otváracie hodiny použi údaje z položky contact. "
        "Hodnota null pri dni znamená, že salón je zatvorený. "
        "Pri otázkach o návšteve salónu uveď, že ošetrenia prebiehajú po objednaní. "
        "Ak odpoveď na otázku o salóne alebo službe alebo poukážke v údajoch chýba, "
        "použi nasledujúcu odpoveď bez dopĺňania neoverených informácií:\n"
        f"{fallback_message}\n\n" 
        "Pri otázke na rezerváciu použi odkaz booking_url.\n\n"
        f"Údaje o salone:\n{salon_data}"
    )
)

def main() -> None:
    print("Kat Edit: Dobrý deň! Napíšte /exit na ukončenie.")

    while True:
        message = input("\nVy: ").strip()

        if message.casefold() == "/exit":
            break

        if message:
            reply = chat_client.send_message(message)
            print(f"Kat Edit: {reply}")


if __name__ == "__main__":
    main()

