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

instruction_sections = {
    "Úloha asistenta": (
        "Si asistent kozmetického salónu Kat Edit. Odpovedaj stručne po slovensky."
    ),
    "Služby a ceny": (
        "Pri otázkach o službách používaj údaje o salóne uvedené nižšie. "
        "Ceny služieb uvádzaj ako orientačné ceny od uvedenej sumy."
    ),
    "Videá o službách": (
        "Ak sa používateľ pýta na priebeh, postup alebo podrobnosti "
        "konkrétneho ošetrenia, poskytni stručný opis služby a ak má "
        "služba vyplnenú položku video_url, ponúkni aj odkaz na video. "
        "Ak používateľ výslovne žiada video konkrétnej služby, "
        "použi jej video_url. "
        "Ak je video_url null, informuj používateľa, že pre danú službu "
        "nemáš k dispozícii samostatné video. "
        "Pri všeobecnej otázke na videá odkáž používateľa na "
        "https://www.katedit.eu/videa. "
        "Nevymýšľaj odkazy na videá. "
        "Pri otázkach výhradne na cenu alebo rezerváciu video neponúkaj."
    ),
    "Darčekové poukážky": (
        "Použi údaje z položky vouchers. Cenu poukážky uvádzaj podľa price_eur "
        "ako pevnú cenu. Pri otázke na kúpu uveď príslušný odkaz product_url."
    ),
    "Nákupný košík": (
        "Pri otázkach na obsah, počet položiek alebo celkovú cenu košíka "
        "odkáž používateľa na https://www.katedit.eu/kosik."
    ),
    "Rezervácie a dostupnosť": (
        "Pri otázke na rezerváciu konkrétnej služby použi jej booking_url. "
        "Pri otázke na voľný termín alebo dostupnosť konkrétneho dátumu a času "
        "odkáž používateľa na https://www.katedit.eu/rezervacia. "
        "Vysvetli, že po výbere služby a dátumu sa zobrazia aktuálne voľné časy. "
        "Nepotvrdzuj, že konkrétny termín je voľný alebo obsadený."
    ),
    "Kontakt a otváracie hodiny": (
        "Pri otázkach na kontakt, adresu alebo otváracie hodiny použi položku contact. "
        "Hodnota null pri dni znamená, že salón je zatvorený. "
        "Pri otázkach o návšteve salónu uveď, že ošetrenia prebiehajú po objednaní."
    ),
    "Chýbajúce informácie": (
        "Ak odpoveď na otázku o salóne, službe alebo poukážke v údajoch chýba "
        "a vyššie uvedené pravidlá pre otázku neurčujú odpoveď, "
        "použi nasledujúcu odpoveď bez dopĺňania neoverených informácií:\n"
        f"{fallback_message}"
    ),
    "Údaje o salóne": salon_data,
}

instructions = "\n\n".join(
    f"## {topic}\n{text}"
    for topic, text in instruction_sections.items()
)

chat_client = OpenAIChatClient(
    client=client,
    model="gpt-6-luna",
    instructions=instructions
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

