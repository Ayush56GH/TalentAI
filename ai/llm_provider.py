class LLMProvider:

    @staticmethod
    def get_llm():
        return ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            temperature=0
        )