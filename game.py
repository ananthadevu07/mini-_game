import random
choices=["rock","paper","scissor"]
while True:
    computer=random.choice(choices)
    user=(input("enter your choices or 'quit' to exit:")).lower()
    if user=='quit':
        print("Thanks for playing")
        break
    elif user not in choices:
        print("Invalid choice. Please choose rock, paper, or scissor.")
    else:
        print("user choose:",user)
        print("computer choose:",computer)
        if computer==user:
            print("it is a tie")
        elif computer=="scissor" and user=="rock":
            print("user wins")
        elif computer=="rock" and user=="paper":
            print("user wins")
        elif computer=="paper" and user=="scissor":
            print("user wins")
        elif computer=="scissor" and user=="paper":
            print("computer wins")
        elif computer=="rock" and user=="scissor":
            print("computer wins")
        elif computer=="paper" and user=="rock":
            print("computer wins")
        else:
            print("invalid choice")
