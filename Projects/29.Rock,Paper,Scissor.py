import random
options = ("Rock","Paper","Scissor")
running =  True

while running:
    player = None
    computer = random.choice(options)
    while player not in options:
        player = input("Enter  your choice (rock, paper, scissors): ").capitalize()
        print(f"player = {player}")
        print(f"computer = {computer}")

        if  player == computer:
            print(f"Both players selected {player}. It's a tie!")  
        elif player == "Rock" and computer == "Scissor":
            print(f"Rock smashes scissors! Player wins!")
        elif player == "Paper" and computer  == "Rock":
            print(f"Paper covers rock! Player wins!")
        elif player == "Scissor" and computer == "Paper":
            print(f"Scissors cuts paper! Player wins!")
        else:
            print(f"Computer wins!")
        play_again = input("Play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks For Playing !!")
            running = False