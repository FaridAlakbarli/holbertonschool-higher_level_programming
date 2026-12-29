#!/usr/bin/python3
for i in range(97, 123):  # 113 101
    if i == 113 or i == 101:
        continue
    else:
        print("{}".format(chr(i)), end="")
