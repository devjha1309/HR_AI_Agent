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
        answer, _ = self.ask_with_sources(question)
        return answer

    def ask_with_sources(self, question):

        results = self.retriever.search(question)
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        if not documents:
            return "I couldn't find that information in the HR knowledge base.", []

        context = "\n\n".join(documents)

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

        sources = list(
            dict.fromkeys(
                metadata["filename"]
                for metadata in metadatas
                if metadata and metadata.get("filename")
            )
        )
        return response.choices[0].message.content, sources
