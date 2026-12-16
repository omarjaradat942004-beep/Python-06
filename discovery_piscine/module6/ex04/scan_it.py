#!/usr/bin/python3
#string[1].find(string[0]) == -1
import sys

lst = sys.argv[1:]
if (len(sys.argv) == 1 or len(sys.argv) != 3  or lst[1].find(lst[0]) == -1):
    print("none")

else:
    print(lst[1].count(lst[0]))
