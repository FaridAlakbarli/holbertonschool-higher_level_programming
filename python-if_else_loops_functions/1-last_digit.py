#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
string1 = "Last digit of"
s5 = "and is greater than 5"
s6 = "and is less than 6 and not 0"
s0 = "and is 0"

if number > 0:
    last_digit = number % 10

    if last_digit > 5:
        print(f"{string1} {number} is {last_digit} {s5}")
    elif last_digit < 6 and last_digit != 0:
        print(f"{string1} {number} is {last_digit} {s6}")

elif number < 0:
    last_digit = - ( abs(number) % 10)

    if last_digit != 0:
        print(f"{string1} {number} is {last_digit} {s6}")
    else:
        print(f"{string1} {number} is {last_digit} {s0}")

else:
    last_digit = 0
    print(f"{string1} {number} is {last_digit} {s0}")
