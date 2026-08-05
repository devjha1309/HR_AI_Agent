from rag.retrieve import Retriever

retriever = Retriever()

results = retriever.search(
    "How many annual leaves do employees get?"
)

print(results["documents"][0][0])