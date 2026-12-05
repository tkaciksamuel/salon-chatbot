from openai import OpenAI

class OpenAIChatClient:
    def __init__(self, client: OpenAI, model:str, instructions:str):
        self.client = client
        self.model = model
        self.instructions = instructions
        self.history: list[dict[str, str]] = []

    def send_message(self, message: str) -> str:
        user_message = {"role": "user", "content": message}

        response = self.client.responses.create(
            model=self.model,
            instructions=self.instructions,
            reasoning={"effort": "none"},
            input=[*self.history, user_message],
        )

        reply = response.output_text
        self._add_to_history(user_message, reply)
        return reply

    def _add_to_history(self, user_message: dict[str, str], reply: str) -> None:
        self.history.extend([
            user_message,
            {"role": "assistant", "content": reply},
        ])