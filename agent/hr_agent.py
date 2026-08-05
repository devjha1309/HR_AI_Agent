import os
from dotenv import load_dotenv
from openai import OpenAI

from rag.retrieve import Retriever
from agent.prompt import SYSTEM_PROMPT

load_dotenv()


class HRAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

        self.retriever = Retriever()

    def ask(self, question):

        results = self.retriever.search(question)

        context = "\n\n".join(results["documents"][0])

        prompt = f"""
HR Context

{context}

Question:

{question}

Answer only using the HR Context.
"""

        response = self.client.chat.completions.create(
            model="gpt-5-mini",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )

        return response.choices[0].message.content