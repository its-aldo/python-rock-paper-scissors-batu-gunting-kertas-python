import random

print("Welcome to Scissors, Rock, Paper Game!")
print(25*"=")

choose = ["scissors", "rock", "paper"]

play = "y"

while play.lower() == "y":
    computer = random.choice(choose)
    player = ""

    while player not in choose:
        player = input("choose scissors, rock, or paper: "). lower()
        if player not in choose:
            print("choise invalid, please try again.")
        print(25*"=")
        
        if player == computer:
            print("The computer selects", computer)
            print("Draw!")
        elif player == "scissors":
            if computer == "rock":
                print("The computer selects", computer)
                print("You Lose!")
            else:
                print("The computer selects", computer)
                print("You Win!")
        elif player == "rock":
            if computer == "paper":
                print("The computer selects", computer)
                print("You Lose!")
            else:
                print("The computer selects", computer)
                print("You Win!")
        elif player == "paper":
            if computer == "scissors":
                print("The computer selects", computer)
                print("You Lose!")
            else:
                print("The computer selects", computer)
                print("You Win!")
    print(25*"=")
    play = input("Wan to play again? (y/t): ")
    
print("Thank You For Playing!")