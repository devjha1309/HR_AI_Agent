class Planner:

    def decide(self, question: str):

        question = question.lower()

        if any(word in question for word in [
            "add",
            "subtract",
            "multiply",
            "divide",
            "salary",
            "calculate"
        ]):
            return "calculator"

        if any(word in question for word in [
            "leave",
            "annual",
            "maternity",
            "paternity",
            "leave balance"
        ]):
            return "leave"

        if any(word in question for word in [
            "holiday",
            "festival",
            "public holiday"
        ]):
            return "holiday"

        if any(word in question for word in [
            "policy",
            "attendance",
            "insurance",
            "travel",
            "wfh"
        ]):
            return "policy"

        return "rag"