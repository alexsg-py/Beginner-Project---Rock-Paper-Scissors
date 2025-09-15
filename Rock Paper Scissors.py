import random

user_wins = 0
computer_wins = 0
draw_counter = 0

options = ["rock", "paper", "scissors"]
user_name = input("What is your name? ")

while True:
    user_pick = input("Pick rock/paper/scissors or q to quit: ").lower()

    random_number = random.randint(0, 2)
    # 0 = rock, 1 = paper, 2 = scissors

    if user_pick == "q":
        break

    if user_pick not in options:
        print("Please input a valid option!")
        continue

    computer_pick = options[random_number]
    print(f"Computer pick: {computer_pick}.")

    if user_pick == "rock" and computer_pick == "scissors":
        user_wins += 1
        print("You won!")
    elif user_pick == "paper" and computer_pick == "rock":
        user_wins += 1
        print("You won!")
    elif user_pick == "scissors" and computer_pick == "paper":
        user_wins += 1
        print("You won!")
    elif user_pick == "rock" and computer_pick == "rock":
        draw_counter += 1
        print("It's a draw!")
    elif user_pick == "paper" and computer_pick == "paper":
        draw_counter += 1
        print("It's a draw!")
    elif user_pick == "scissors" and computer_pick == "scissors":
        draw_counter += 1
        print("It's a draw!")
    else:
        computer_wins += 1
        print("You lost!")

print(f"Thank you for playing! The total score is -> {user_name}-{user_wins} : Computer-{computer_wins}.")
print(f"Total draws: {draw_counter}.")
print("Goodbye!")
