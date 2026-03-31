import random

# Welcome message
print("🚀 Welcome to Asteroid Dodger!")
print("You are piloting a spaceship. Dodge or shoot the asteroids!")
print("Controls: L = move left, R = move right, S = shoot\n")

# Initial setup
lanes = ["Left", "Center", "Right"]
player_position = "Center"
score = 0
game_over = False

# Game loop
while not game_over:
    asteroid_position = random.choice(lanes)
    print(f"Asteroid ahead! It’s in the {asteroid_position} lane.")
    print(f"Your spaceship is in the {player_position} lane.")

    move = input("Move (L=left, R=right, S=shoot): ").upper()

    # Update spaceship position
    if move == "L":
        player_position = "Left"
    elif move == "R":
        player_position = "Right"

    # Check what happens
    if move == "S":
        if asteroid_position == player_position:
            print("You shot the asteroid! 💥")
            score += 1
        else:
            print("You fired, but there was nothing there.")
            score += 0
    else:
        if asteroid_position == player_position:
            print("💥 Oops! You got hit. Game over.")
            game_over = True
        else:
            print("You dodged the asteroid! ✅")
            score += 1

    print(f"Score: {score}\n")

print(f"Final score: {score}")
print("Thanks for playing!")
