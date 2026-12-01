"""
CP1404/CP5632 - Practical
Answer the following questions:
1. When will a ValueError occur?
2. When will a ZeroDivisionError occur?
3. Could you change the code to avoid the possibility of a ZeroDivisionError?
"""

# 1. A ValueError occurs when the user enters something that cannot be
#    converted to an integer by int(), e.g. letters, an empty string, or
#    a decimal such as "3.5".
# 2. A ZeroDivisionError occurs when the denominator entered is 0
#    (and both inputs were valid integers), because we then divide by zero.
# 3. Yes. Use a while loop after reading the denominator to keep asking
#    until the user enters a non-zero value, so the division is never by zero.

result = 0
is_finished = False
while not is_finished:
    try:
        result = int(input("Enter a valid integer: "))
        is_finished = True
    except ValueError:
        print("Please enter a valid integer.")
print("Valid result is:", result)