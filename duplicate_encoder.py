#!/user/bin/env python3

#Starts with a list of 2 empty lists.
#loops through the word and if it is not in character list add it to
#the character list. If it is already in the character list, it is a
#duplicate so it is added to the duplicate list. Once it is done
#looping through the word, It loops through it again and if a character
#is found in the duplicate list, a ")" is appended to the encoded word.
#if not, it appends a "(" to the encoded word.
#note that it is not case sensitve so .upper() method is used for logic.

def duplicate_encode(word):
    characters = []
    duplicate = []
    encodedWord = ""
    for i in word:
        if i.upper() not in characters:
            characters.append(i.upper())
        else:
            duplicate.append(i.upper())
    
    for i in word:
        if i.upper() in duplicate:
            encodedWord += ")"
        else:
            encodedWord += "("

    print(encodedWord)

def main():
    duplicate_encode("Hello")

main()

