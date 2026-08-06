class HolidayTool:

    def __init__(self):

        self.holidays = [
            "New Year's Day",
            "Republic Day",
            "Labor Day",
            "Independence Day",
            "Gandhi Jayanti",
            "Diwali",
            "Christmas Day"
        ]

    def list_holidays(self):

        return self.holidays

    def total_holidays(self):

        return len(self.holidays)

    def is_holiday(self, holiday_name: str):

        return holiday_name in self.holidays