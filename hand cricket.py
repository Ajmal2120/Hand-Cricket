import random
balls=int(input("enter number of overs"))
balls= balls*6
print("no of balls:",balls)
player_score=0
computer_score=0

#toss
toss=input("enter your call for toss:\n H for heads T for tails:")
toss_result=random.choice(['H','T'])
if toss==toss_result:
    print("you won the toss")
    choice=input("enter your choice to bat or bowl first:\n B for bat F for field:")
    if choice=='B':
        batting_player='user'
    else:
        batting_player='computer'
else:
    print("computer won the toss")
    choice=random.choice(['B','F'])
    if choice=='B':
        batting_player='computer'
        print("computer chose to bat first")
    else:
        batting_player='user'
        print("computer chose to field first")
print(f"{batting_player} will bat first")
#batting first
if batting_player=='user':
    for ball in range(balls):
        user_input=int(input("enter your run (0-6):"))
        if user_input>6:
            print("invalid input, enter a number between 0 and 6")
            continue
        else:
            computer_input=random.randint(0,6)
            print(f"computer played: {computer_input}")
            if user_input==computer_input:
                print("you are out!")
                break
            else:
                player_score+=user_input
        print(f"your total score: {player_score}")
        print("computer's turn to bat")
        for ball in range(balls):
            user_input=int(input("enter your bowl (0-6):"))
            computer_input=random.randint(0,6)
            print(f"computer played: {computer_input}")
            if user_input==computer_input:
                print("computer is out!")
                break
            else:
                computer_score+=computer_input
            if computer_score>player_score:
                print("computer has surpassed your score!")
                break
    print(f"computer's total score: {computer_score}")

#bowling first
elif batting_player=="computer":
    for ball in range(balls):
        user_input=int(input("enter your bowl (0-6):"))
        computer_input=random.randint(0,6)
        print(f"computer played: {computer_input}")
        if user_input==computer_input:
            print("computer is out!")
            break
        else:
            computer_score+=computer_input
        print(f"computer's total score: {computer_score}")
    print("your turn to bat")
    for ball in range(balls):
        user_input=int(input("enter your run (0-6):"))
        if user_input>6:
            print("invalid input, enter a number between 0 and 6")
            continue
        else:
            computer_input=random.randint(0,6)
            print(f"computer played: {computer_input}")
            if user_input==computer_input:
                print("you are out!")
                break
            else:
                player_score+=user_input
    print(f"your total score: {player_score}")

#result
if player_score>computer_score:
    print("congratulations! you won the match")
elif computer_score>player_score:
    print("computer won the match! better luck next time")