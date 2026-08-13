from app.services.llm_service import LLMService

class RAGAgent:

    def __init__(self):

        self.llm = LLMService()

    async def ask(self, question):

        context = """
Customers can return products within 30 days.
"""

        answer = self.llm.generate(
            question=question,
            context=context
        )

        return answer