from tools import (
    CalculatorTool,
    HolidayTool,
    LeaveTool,
    PolicyTool,
)

calculator = CalculatorTool()
holiday = HolidayTool()
leave = LeaveTool()
policy = PolicyTool()

print("=" * 60)
print(calculator.add(20, 30))

print("=" * 60)
print(calculator.calculate_salary(50000))

print("=" * 60)
print(holiday.list_holidays())

print("=" * 60)
print(leave.calculate_leave_balance(7))

print("=" * 60)
print(policy.get_policy("wfh"))