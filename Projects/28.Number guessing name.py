# Python number guessing game
import random

lowest_num = 1
highest_num = 10
guesses = 0
chance = 0
answer = random.randint(lowest_num, highest_num)
while True:
    guess = input(f"Enter a Number between {lowest_num} and {highest_num} : ")
    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        if guess > highest_num or guess < lowest_num:
            print("The number is out of range !!")
        elif guess < answer:
            print("Too Low!!")
        elif guess > answer:
            print("Too High!!")
        else:
            print(f"CORRECT!! The answer is {answer}")
            print(f"Number of guesses = {guesses}")
            break
    else:
        print(f"Invalid enter a number between {lowest_num} and {highest_num}.")





