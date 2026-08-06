from agent.planner import Planner

planner = Planner()

questions = [
    "How many annual leaves do I get?",
    "What are the company holidays?",
    "Calculate my yearly salary",
    "Explain WFH policy",
    "What is Artificial Intelligence?"
]

for q in questions:

    print("=" * 50)
    print(q)

    print("Route :", planner.decide(q))