import random

print(random.randint(5, 20))
print(random.randrange(3, 10, 2))
print(random.uniform(2.5, 5.5))

# Line 1: I saw 13 (your own result will differ).
#   Smallest possible: 5, largest possible: 20 (both ends included).

# Line 2: I saw 7 (your own result will differ).
#   Smallest possible: 3, largest possible: 9 (stop value 10 is excluded).
#   Could line 2 produce a 4? No: step is 2, so only 3, 5, 7, 9 are possible.

# Line 3: I saw 3.817... (your own result will differ).
#   Smallest possible: about 2.5, largest possible: about 5.5.

# Random number between 1 and 100 inclusive:
print(random.randint(1, 100))