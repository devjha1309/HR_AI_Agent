from tools import (
    CalculatorTool,
    HolidayTool,
    LeaveTool,
    PolicyTool,
)


class ToolExecutor:

    def __init__(self):
        self.calculator = CalculatorTool()
        self.leave = LeaveTool()
        self.holiday = HolidayTool()
        self.policy = PolicyTool()

    def execute(self, tool_name, question):

        if tool_name == "holiday":
            return self.holiday.list_holidays()

        if tool_name == "leave":
            return self.leave.annual_leave_policy()

        if tool_name == "policy":
            return self.policy.list_policies()

        return None