#!/usr/bin/env python3

#Jaden Casing Strings
#https://www.codewars.com/kata/5390bac347d09b7da40006f6/train/python
#Its pretty simple, all it does is capitalize the first letter of each word
#simply splits up the words into a list and capitalizeds them using a ranged based
#for loop so I can modify the strings. I then join them together into one string using
#white space and return the string

def to_jaden_casing(string):
    splitString = string.split(" ")

    for i in range(len(splitString)):
        splitString[i] = splitString[i].capitalize() 

    string = " ".join(splitString)

    return string

def main():
    print(to_jaden_casing("hello i am steve"))

main()
