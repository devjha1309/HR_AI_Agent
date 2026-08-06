class PolicyTool:

    def __init__(self):

        self.policies = {
            "attendance": "Employees are expected to work from 9:00 AM to 6:00 PM.",
            "leave": "Employees receive 18 days of annual leave and 12 days of sick leave.",
            "wfh": "Employees may work remotely up to two days each week.",
            "travel": "Business travel requires manager approval.",
            "insurance": "Employees are covered under the company group medical insurance.",
            "performance": "Performance reviews are conducted twice each year."
        }

    def get_policy(self, policy_name: str):

        return self.policies.get(
            policy_name.lower(),
            "Policy not found."
        )

    def list_policies(self):

        return list(self.policies.keys())