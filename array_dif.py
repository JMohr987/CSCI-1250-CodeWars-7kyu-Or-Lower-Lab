#!/usr/bin/env python3

#Array.def
#https://www.codewars.com/kata/523f5d21c841566fde000009/train/python
#The goal is to return a list with all of the numbers in a that are not
#in b. The code loops through each element of a and checks to see if it
#is in b. If it is in b, it goes to the next iteration in the for loop.
#if not, it appends that element of a to C, the list returned.
#I chose to check for a i in b instead of i not in b to avoid nested
#if statements

def array_diff(a, b):
    c = []

    for i in a:
        if i in b:
            continue
        
        if i not in c:
            c.append(i)

    return c

def main():
    a = [1, 2, 3, 2, 2, 3]
    b = [2]

    print(array_diff(a, b))

main()
