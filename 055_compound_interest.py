"""
Exercise 55: Compound Interest
"""

principal, rate, time = 1000, 10, 2
amount = principal * (1 + rate / 100) ** time
print(amount)
