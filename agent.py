from pathlib import Path
import json
from dotenv import load_dotenv
from openai import OpenAI

from openai_chat_client import OpenAIChatClient

load_dotenv()

client = OpenAI()

knowledge_path = Path(__file__).with_name("knowledge_base.json")

with knowledge_path.open(encoding="utf-8") as file:
    knowledge_base = json.load(file)

salon_data = json.dumps(knowledge_base, ensure_ascii=False, indent=2)

chat_client = OpenAIChatClient(
    client=client,
    model="gpt-6-luna",
    instructions=(
        "Si asistent kozmetického salónu Kat Edit. Odpovedaj stručne po slovensky. "
        "Pri otázkach o službách používaj údaje uvedené nižšie. "
        "Cenu uvádzaj ako orientačnú cenu od uvedenej sumy. "
        "Ak údaj chýba, povedz, že ho nemáš k dispozícii. "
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

