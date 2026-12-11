"""
Exercise 62: Check Leap Year
"""

year = 2024
print(year % 400 == 0 or (year % 4 == 0 and year % 100 != 0))
