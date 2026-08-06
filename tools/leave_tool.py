class LeaveTool:

    def __init__(self):

        self.annual_leave = 18
        self.sick_leave = 12
        self.maternity_leave = 26
        self.paternity_leave = 4

    def annual_leave_policy(self):

        return f"Employees receive {self.annual_leave} days of annual paid leave."

    def sick_leave_policy(self):

        return f"Employees receive {self.sick_leave} days of sick leave."

    def maternity_leave_policy(self):

        return f"Primary caregivers receive {self.maternity_leave} weeks of maternity leave."

    def paternity_leave_policy(self):

        return f"Secondary caregivers receive {self.paternity_leave} weeks of paternity leave."

    def calculate_leave_balance(self, used_leave: int):

        remaining = self.annual_leave - used_leave

        if remaining < 0:
            remaining = 0

        return {
            "Annual Leave": self.annual_leave,
            "Used Leave": used_leave,
            "Remaining Leave": remaining
        }