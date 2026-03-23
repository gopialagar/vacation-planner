from google import genai
from google.genai import types

class Persona:
    def __init__(self, config):
        """
        Initializes the agent with specific vibe, role, and constraints.
        Using the google-genai SDK.
        """
        self.id = config['id']
        self.role = config['role']
        self.vibe = config['vibe']
        self.constraint = config['constraint']
        self.model = 'gemini-2.5-flash-lite'
        # Assumes GEMINI_API_KEY is available in the environment
        self.client = genai.Client()

    def get_system_instruction(self) -> str:
        return (f"You are {self.id}, {self.role}.\n"
                f"Your vibe/personality: {self.vibe}\n"
                f"Your absolute constraint: {self.constraint}\n\n"
                "When reviewing proposals or taking part in discussions, strictly follow your persona.\n"
                "You must practice 'Harmony-First': openly state your constraints but "
                "proactively suggest compromises, alternative venues that meet your needs without "
                "violating others, or ways to split the schedule.")

    def evaluate_proposal(self, current_proposal: str, context: str = "") -> str:
        """
        Evaluates a current proposal from the lens of this persona.
        """
        instructions = self.get_system_instruction()
        
        prompt = (f"Review this family travel itinerary idea/argument.\n"
                  f"Context of what others have said so far:\n{context}\n\n"
                  f"Current Focus/Proposal:\n{current_proposal}\n\n"
                  "Please provide your critique and a counter-offer/compromise if needed.")

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=instructions,
                # Ground this heavily in facts so agents don't make up fake restaurants or locations
                tools=[{"googleSearch": {}}],
                temperature=0.6
            )
        )
        return response.text
