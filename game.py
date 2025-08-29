import random   # this will help the computer pick rock, paper or scissors randomly

# I thought of making a small function just to check who wins each round
def decide_round_winner(user_pick, comp_pick):
    # if both sides pick the same thing then it's simply a tie
    if user_pick == comp_pick:
        return "tie"
    # below I check the normal rules: rock beats scissors, scissors beats paper, paper beats rock
    elif (user_pick == "rock" and comp_pick == "scissors") or \
         (user_pick == "scissors" and comp_pick == "paper") or \
         (user_pick == "paper" and comp_pick == "rock"):
        return "user"
    else:
        # if it’s not a tie and not user win, then obviously computer wins
        return "computer"


# I need to keep track of how many rounds each side has won
user_points = 0
computer_points = 0

print("==== Rock Paper Scissors ====")
print("We will play 5 rounds. Let’s see who wins overall!\n")

# play exactly 5 rounds using a for loop
for round_number in range(1, 6):
    print("Round", round_number)

    # ask the user to type in their choice
    user_choice = input("Type rock, paper, or scissors: ").lower()

    # just in case user types something wrong, keep asking until it’s valid
    while user_choice not in ["rock", "paper", "scissors"]:
        print("That’s not a valid choice, please try again.")
        user_choice = input("Type rock, paper, or scissors: ").lower()

    # computer makes its choice randomly
    computer_choice = random.choice(["rock", "paper", "scissors"])

    # show what both sides chose
    print("You picked:", user_choice)
    print("Computer picked:", computer_choice)

    # now check the result of this round
    outcome = decide_round_winner(user_choice, computer_choice)

    if outcome == "tie":
        print("This round is a tie!\n")
    elif outcome == "user":
        print("Nice! You win this round.\n")
        user_points += 1
    else:
        print("Computer wins this round.\n")
        computer_points += 1


# after 5 rounds, we announce the overall winner
print("===== Game Over =====")
print("Your score:", user_points)
print("Computer score:", computer_points)

if user_points > computer_points:
    print("Congratulations, you are the overall winner!")
elif computer_points > user_points:
    print("Computer is the overall winner this time. Better luck next time!")
else:
    print("The game ended in a tie overall!")
