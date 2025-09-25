#!/usr/bin/env python3

#Stop gninnipS My sdroW!
#https://www.codewars.com/kata/5264d2b162488dc400000001
#Goal is to reverse all words >= 5 characters in length.
#Do the classic of splitting sentences into lists of words.
#Then I loop through the list of words and if it has a length
#greater than or equal to 5 it reverses them by using [::-1].
#Then joins the list into one string and returns it

def spin_words(sentence):
    splitSentence = sentence.split(" ")

    for i in range(len(splitSentence)):
        if(len(splitSentence[i]) >= 5):
            splitSentence[i] = splitSentence[i][::-1]

    sentence = " ".join(splitSentence) 

    return sentence

def main():

    print(spin_words("Hi Hello Concatonate"))

main()
