from agent.hr_agent import HRAgent

agent = HRAgent()

print("🤖 Enterprise HR AI Agent")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    answer = agent.ask(question)

    print("\nAI:", answer)
    print()