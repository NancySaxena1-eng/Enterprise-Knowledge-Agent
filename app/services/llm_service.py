import os

from openai import OpenAI


class LLMService:

    def __init__(self):

        self.local_mode = (
            os.getenv("LOCAL_MODE", "true").lower()
            == "true"
        )

        if not self.local_mode:
            self.client = OpenAI()
        else:
            self.client = None

    def generate(
        self,
        question: str,
        context: str = ""
    ):

        # -----------------------------------------
        # LOCAL DEVELOPMENT MODE
        # -----------------------------------------

        if self.local_mode:

            return self.local_response(
                question,
                context
            )

        # -----------------------------------------
        # OPENAI MODE
        # -----------------------------------------

        prompt = f"""
You are an enterprise knowledge assistant.

Answer the user's question using the provided context.

Context:
{context}

Question:
{question}

If the context does not contain enough
information, say that you don't know.
"""

        response = self.client.chat.completions.create(

            model="gpt-4o-mini",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.2
        )

        return response.choices[0].message.content

    def local_response(
        self,
        question: str,
        context: str = ""
    ):

        if context:

            return (
                "LOCAL DEVELOPMENT MODE\n\n"
                "I found the following information "
                "from the knowledge base:\n\n"
                f"{context}\n\n"
                f"Your question was:\n"
                f"{question}\n\n"
                "OpenAI is currently disabled, so "
                "this is a retrieval-only response."
            )

        return (
            "LOCAL DEVELOPMENT MODE\n\n"
            "No knowledge-base context was found "
            "for this question.\n\n"
            f"Question: {question}\n\n"
            "OpenAI is currently disabled."
        )