import json
from pathlib import Path


class KnowledgeBase:
    def __init__(self):
        self.directory = Path(__file__).with_name("knowledge_base")
        self.contact = self._load_file("contact.json")
        self.services = self._load_file("services.json")
        self.vouchers = self._load_file("vouchers.json")
        self.products = self._load_file("products.json")

    def _load_file(self, filename: str):
        with (self.directory / filename).open(encoding="utf-8") as file:
            return json.load(file)

    def as_prompt_text(self) -> str:
        return json.dumps(
            {
                "contact": self.contact,
                "services": self.services,
                "vouchers": self.vouchers,
                "products": self.products,
            },
            ensure_ascii=False,
            indent=2,
        )