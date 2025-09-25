#!/usr/bin/env python3
#break camelCase
#https://www.codewars.com/kata/5208f99aee097e6552000148/train/python
#The loop starts at the provided index, the first being 0.
#I loop through the string until I find the first capitalized letter.
#Then I break the string at that index and insert a space in between.
#It then saves the index + 2 so that is starts after the catpital letter.
#I break out of the loop and start a new one because modifying a string while
#iterating through it will cause errors. (Not sure about python but it definitely
#does in other languages becuase of memory address stuff that I don't want to explain
#here as this is already too long and you already know why it causes issues.
#Before starting the next loop it checks to see if it is done to break out of the
#while loop if it is.
#probably could have done this with recursion to get rid of the while loop but
#it would be akward because the function would have multiple return values
#because I can't pass the startIndex variable by reference. :/

def solution(s):
    if len(s) == 0:
        return ""

    continueLoop = False
    startIndex = 0
    while(True):
        continueLoop = False
        for i in range(startIndex, len(s)):
            if s[i].isupper() == True:
                s = s[:i] + " " + s[i:]
                continueLoop = True
                startIndex = i + 2 
                break
            
        if(not continueLoop):
            break

    return s


def main():
    print(solution("helloWorld"))


main()
