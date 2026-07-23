from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


class LLMService:

    @staticmethod
    def generate(prompt):

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        return {
            "answer": response.text
        }

        print("=" * 50)
        print(prompt)
        print("=" * 50)