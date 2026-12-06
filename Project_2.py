# write a program to that genrates a random number and asks the user to guess it

import random
n = random.randint(1,50)
a = -1
guesses = 0

while (a != n):
    guesses += 1
    a = int(input("guess the number: "))
    if(a > n):
        print("Please enter the lower number")
    else:
        print("Please enter the higher number")
        
print(f"You have guessed the correct number in {guesses} attempts")