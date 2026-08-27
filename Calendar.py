import calendar

month = int(input("Enter month (1-12): "))
year = int(input("Enter year (e.g., 2024): "))

print("\n", calendar.month(year, month))