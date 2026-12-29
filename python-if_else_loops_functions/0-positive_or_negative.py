#!/usr/bin/python3
import random
number = random.randint(-10, 10)
if number < 0:
    print("Number is negative")
elif number > 0:
    print("Number is positive")
else:
    print("Number is zero")