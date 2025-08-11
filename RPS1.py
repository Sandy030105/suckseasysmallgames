import random

def get_choices():
    options=["paper","rock","scissors"]
    player_choice=input("Enter a choice(rock,paper,scissors:)")
    computer_choice=random.choice(options)
    choices={"player":player_choice,"computer":computer_choice}
    return choices

def check_win(player,computer):
    print(f"You chose {player},computer chose {computer}") #fstrings #("You chose"+player+", computer chose"+computer) #concatenating strings
    if player==computer: #if-elif-else statments
        return "It's a tie! :D"
    elif player=="rock":
        if computer=="scissors":
            return "Rock smashes scissors! You win! :0"
        else:
            return "Paper covers rock! You lose. xDD"
    elif player=="paper":
        if computer=="scissors":
            return "Scissors cuts paper! You lose. XDDD"
        else:
            return "Paper covers rock! You win! :0"
    elif player=="scissors":
        if computer=="paper":
            return "Scissors cuts paper! You win! :0"
        else:
            return "Rock smashes scissors! You lose. XDDD"

def play():
    choices=get_choices()
    result=check_win(choices["player"],choices["computer"])  #accessing values through keys
    print(result)
    print("Want to play again?(Y/N)")
    a=input()
    if a=="Y" or "y":
        play()
    else:
        print("Thanks for playing the game :33")
