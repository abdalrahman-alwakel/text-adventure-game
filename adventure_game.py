import time
import random


# Print a message with a specified delay.
def print_pause(message, delay=2):
    print(message)
    time.sleep(delay)


# Display the introduction messages of the game.
def display_intro():
    messages = [
        "Welcome To Enchanted Forest Adventure",
        "You find yourself standing at the edge of a mysterious forest.",
        "Welcome to the game of adventures fun game",
        "You have just arrived in the enchanted forest.",
        "It takes you to another world of fun and thrill.",
        "We will help you during the game choices,",
        "but you have to think well before each selection so you can win.",
        "Good luck",
        "But beware, dangers lurk in the shadows!",
        "You now have three options: the house, the cave, and the forest path",
        "What are you going to choose?"
    ]
    for msg in messages:
        print_pause(msg)


# Simulate encountering an enemy at a specific location in the game.
def encounter_enemy(location):
    enemies = {
        "house": {
            "a thief": ["Knife", "Sword"],
            "a ghost": ["Fire"],
            "a dragon": ["Fire"],
            "a giant spider": ["Axe", "Spear"],
            "a dangerous dog": ["Crossbow", "Bow"],
        },
        "cave": {
            "a wild animal": ["Spear", "Crossbow"],
            "a bandit": ["Sword", "Knife"],
            "a dragon": ["Fire"],
            "snakes": ["Fire", "Axe"],
        },
        "forest": {
            "tigers": ["Bow", "Spear"],
            "lions": ["Spear", "Bow"],
            "wolves": ["Axe", "Knife"],
            "elephants": ["Fire"]
        }
    }
    if location not in enemies:
        return False

    enemy, weapons = random.choice(list(enemies[location].items()))
    print_pause(f"You have encountered {enemy} in the {location}")
    print_pause(f"To defeat {enemy}, you need: {', '.join(weapons)}")
    return enemy, weapons


# Prompt the player to choose a weapon to defeat the enemy.
def choose_weapon(enemy, valid_weapons):
    print("Check the correct entries to win.")
    print_pause("Note: Be careful when choosing weapons. If you choose an "
                "incorrect weapon not on the kill list, you will lose.")

    weapons = ["Knife", "Sword", "Axe", "Spear", "Crossbow", "Bow", "Fire"]

    for i, weapon in enumerate(weapons, 1):
        print(f"{i}. {weapon}")

    while True:
        choice = input("Enter the number of your weapon choice: ")
        if choice.isdigit() and 1 <= int(choice) <= 7:
            weapon = weapons[int(choice) - 1]
            print_pause(f"You have chosen the {weapon}.")
            if weapon in valid_weapons:
                print_pause(f"You defeated {enemy} with your {weapon}!")
                return "success"
            else:
                print_pause(f"You lose to {enemy} with your {weapon}!")
                return "failure"
        else:
            print("Invalid choice. Please try again.")


# Display the description of a specific location in the game.
def display_location_description(location):
    descriptions = {
        "house": [
            "You are now inside the house.",
            "The house is small, not big",
            "Discover the things in the house, it's amazing and wonderful"
        ],
        "cave": [
            "You are now inside the cave.",
            "Discover the things in the cave, it's amazing and wonderful",
        ],
        "forest": [
            "You are now on the forest path.",
            "Discover the things in the forest, it's amazing and wonderful"
        ]
    }
    for message in descriptions[location]:
        print_pause(message)


# Simulate an event occurring at a specific location in the game.
def location_event(location):
    events = {
        "house": [
            "You found a mysterious old book.",
            "There is a strange noise coming from the attic.",
            "You discovered a hidden door behind a bookshelf.",
            "A friendly cat greets you.",
            "You see a dusty portrait on the wall.",
            "A ghostly figure appears briefly in the mirror.",
            "You find a secret stash of old coins under the floorboards."
        ],
        "cave": [
            "You hear the sound of dripping water echoing through the cave.",
            "You find an ancient artifact buried in the ground.",
            "There are strange markings on the cave walls.",
            "A bat flies past you quickly.",
            "You found a hidden treasure chest full of gold.",
            "A mysterious glowing crystal catches your eye.",
            "You hear distant, eerie whispers."
        ],
        "forest": [
            "You see a mysterious old book.",
            "You found tree sap.",
            "You found food in the grass.",
            "You see domestic and wild animals.",
            "You found a strange noise coming from the attic."
        ]
    }
    print_pause(random.choice(events[location]))


# Determine the outcome of the game based on the player's score.
def determine_outcome(score):
    if score >= 10:
        result = f"Congratulations! You've won with a score of {score}."
    elif score <= 0:
        result = f"Sorry, you've lost with a score of {score}."
    else:
        result = f"Game Over! Your final score is {score}."
    print_pause(result)


# Prompt the player to play again or quit the game.
def play_again(score):
    while True:
        choice = input("Would you like to play again? (yes/no): ").lower()
        if choice == "yes":
            print_pause("Welcome back to the game! Let's start again!")
            score = 0
            display_intro()
            return True, score
        elif choice == "no":
            determine_outcome(score)
            print_pause("Thank you for playing!")
            return False, score
        else:
            print_pause("Invalid input. Please enter 'yes' or 'no'.")


# Main function to run the game loop.
def play_game():
    score = 0
    visited_locations = set()

    display_intro()

    while True:
        print("\nChoose your path:")
        print("1. The House")
        print("2. The Cave")
        print("3. The Forest Path")

        try:
            choice = input("Enter 1, 2, or 3: ").strip()
        except UnicodeDecodeError:
            print_pause("Error reading your input. Please try again.")
            continue

        if choice not in ["1", "2", "3"]:
            print_pause("Invalid input. Please enter 1, 2, or 3.")
            continue

        location = {
            "1": "house",
            "2": "cave",
            "3": "forest"
        }[choice]

        display_location_description(location)
        location_event(location)
        enemy, valid_weapons = encounter_enemy(location)

        if choose_weapon(enemy, valid_weapons) == "success":
            score += random.randint(1, 10)
        else:
            score -= random.randint(1, 5)

        visited_locations.add(location)

        determine_outcome(score)

        if len(visited_locations) < 3:
            while True:
                try:
                    new_path = input("Choose a new path? (yes/no): ").lower()
                    if new_path == "yes":
                        break
                    elif new_path == "no":
                        keep_playing, score = play_again(score)
                        if keep_playing:
                            break
                        else:
                            return
                    else:
                        print_pause("Invalid input. Enter 'yes' or 'no'.")
                except UnicodeDecodeError:
                    print_pause("Error reading your input. Try again.")
        else:
            keep_playing, score = play_again(score)
            if keep_playing:
                break
            else:
                return


if __name__ == "__main__":
    play_game()
