from pathlib import Path
import json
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
        "Cenu uvádzaj ako orientačnú cenu od uvedenej sumy. "
        "Pri otázkach na kontakt alebo adresu použi údaje z položky contact. "
        "Ak odpoveď na otázku o salóne alebo službe v údajoch chýba, "
        "použi nasledujúcu odpoveď bez dopĺňania neoverených informácií:\n"
        f"{fallback_message}\n\n" 
        "Pri otázke na rezerváciu použi odkaz booking_url.\n\n"
        f"Údaje o službách:\n{salon_data}"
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

