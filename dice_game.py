import random

def roll():
    pos = random.randrange(1, 7)
    return pos

score = 0

while True:
    try:
        number = int(input("Enter the number of players: "))

        if number < 2:
            print("More than 2 players are required")

        else:
            print("You can continue")
            scores = [0] * number
            break

    except ValueError:
        print("Invalid Input")

for player in range(number):

    print("Player", player + 1, "'s turn")

    while True:

        user = input("Do you wanna continue? ")

        if user == "yes":
            value = roll()
            print("You rolled: --", value)

            scores[player] = scores[player] + value
            print("Current score", scores[player])

            if scores[player] > 20:
                scores[player] = 0
                print(f"Player {player + 1} lost his score == {scores[player]}")
                break

        elif user == "no":
            break

    print("Your final score is", scores[player])

print(scores)

highest = max(scores)
winner = scores.index(highest) + 1

print(f"Game Over \nWinner is Player {winner}")
