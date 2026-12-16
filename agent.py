from dotenv import load_dotenv
from openai import OpenAI

from openai_chat_client import OpenAIChatClient
from knowledge_base import KnowledgeBase
from instructions import SYSTEM_INSTRUCTIONS
from fewshot_examples import format_fewshot_examples

load_dotenv()

client = OpenAI()

knowledge_base = KnowledgeBase()
contact = knowledge_base.contact
salon_data = knowledge_base.as_prompt_text()

fallback_message = (
    "Túto informáciu nemám k dispozícii. "
    "Môžete sa obrátiť priamo na majiteľku salónu "
    f"na čísle {contact['phone']} alebo e-mailom na {contact['email']}."
)

instructions = (
    f"{SYSTEM_INSTRUCTIONS}\n\n"
    f"Ak požadovaná informácia chýba, použi túto odpoveď:\n"
    f"{fallback_message}\n\n"
    f"{format_fewshot_examples()}\n\n"
    f"ZNALOSTNÁ BÁZA SALÓNU:\n"
    f"{salon_data}"
)

def create_chat_client() -> OpenAIChatClient:
    return OpenAIChatClient(
        client=client,
        model="gpt-6-luna",
        instructions=instructions
    )

def main() -> None:
    chat_client = create_chat_client()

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
