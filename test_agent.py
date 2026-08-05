from agent.hr_agent import HRAgent

agent = HRAgent()

while True:

    question = input("\nAsk HR > ")

    if question.lower() == "exit":
        break

    answer = agent.ask(question)

    print("\nAI Answer\n")
    print(answer)