from google import genai
from google.genai import types

class Orchestrator:
    def __init__(self, config):
        self.config = config
        self.id = config['id']
        self.model = config.get('model', 'gemini-1.5-pro')
        self.instructions = config['instructions']
        self.client = genai.Client()

    def synthesize(self, original_request: str, debate_transcript: str) -> str:
        sys_inst = (f"You are {self.id}, the tie-breaking Orchestrator.\n"
                    f"Your Strategy: {self.config.get('strategy', 'collaborative_negotiation')}\n"
                    f"Instructions across the board:\n{self.instructions}")

        prompt = (f"Original Family Request: {original_request}\n\n"
                  f"Debate Transcript Among Family:\n{debate_transcript}\n\n"
                  "Please synthesize a final itinerary based on this robust debate. "
                  "Explicitly call out how each member's core constraint was resolved, "
                  "and provide the final Harmony Score out of 100 based on how well "
                  "we achieved a 70%+ overlap.")

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=sys_inst,
                tools=[{"googleSearch": {}}],
                temperature=0.4
            )
        )
        return response.text
