#!/usr/bin/python3gi
def islower(c):
    if ord(c) < 91:
        status = "upper"
    else:
        status = "lower"
    return status
print(f"{c} is {status}")
