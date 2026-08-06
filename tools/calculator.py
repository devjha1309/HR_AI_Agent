class CalculatorTool:

    def add(self, a: float, b: float):
        return a + b

    def subtract(self, a: float, b: float):
        return a - b

    def multiply(self, a: float, b: float):
        return a * b

    def divide(self, a: float, b: float):
        if b == 0:
            return "Division by zero is not allowed."

        return a / b

    def calculate_salary(self, monthly_salary: float):

        yearly_salary = monthly_salary * 12

        return {
            "monthly_salary": monthly_salary,
            "yearly_salary": yearly_salary
        }