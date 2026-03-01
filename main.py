#   Guess the Number program

import random;

secretNum = random.randint(1,100)
tryTimes = 0
while(tryTimes<3) :
    guessNum = int(input("Guess the Number between 1 - 100: "))
    if (guessNum > secretNum) :
        print("Your guess is too high")
    elif(guessNum < secretNum) :
        print("Your guess is too low")  
    else :
        print("Congratulation, Your Guess is correct")
        break
    tryTimes = tryTimes + 1
if(tryTimes == 3 and (guessNum != secretNum)) :
    print("Sorry, Better Luck Next Time, Secret Number is :", secretNum)

# -----------------------------------------------------------------
#  Scramble the word program

import random

words = ['python', 'javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium']

org_word = random.choice(words)

scramble = list(org_word)
random.shuffle(scramble)
scrambled_word = ''.join(scramble)

print("Unscramble the word:", scrambled_word)

attempts = 3

while(attempts > 0):
    check  =  input()
    if(check == org_word):
        print('congratulations,You have guessed correctly')
        break
    else :
        print('Your guess is wrong. Try one more time')
    attempts = attempts - 1

if(attempts == 0 and check != org_word):
    print('Sorry, Better Luck Next Time. The Word is :',org_word)

