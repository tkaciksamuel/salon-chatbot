from dotenv import load_dotenv
from openai import OpenAI

from openai_chat_client import OpenAIChatClient

load_dotenv()
client = OpenAI()

chat_client = OpenAIChatClient(
    client=client,
    model="gpt-6.2-astra",
    instructions=(
        "Si asistent kozmetického salónu Kat Edit. "
        "Odpovedaj stručne po slovensky. "
        "Ak nepoznáš cenu, otváracie hodiny alebo podrobnosti "
        "o službe, povedz, že túto informáciu nemáš."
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

