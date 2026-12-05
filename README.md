# 🌲 Enchanted Forest: Text-Based Adventure Game

![Python](https://img.shields.io/badge/Python-3.6%2B-blue?logo=python&logoColor=white)

An interactive console game written in Python. The player explores an enchanted forest, faces random enemies, and has to pick the right weapon to survive. Enemies, events and score changes are random, so every playthrough is different.

It was my final project for the **Digital Egypt Cubs Initiative (DECI) Level 2 Nanodegree**, offered by **Udacity** with Egypt's **Ministry of Communications and Information Technology (MCIT)**.

---

## Gameplay

1. The game opens with a short story intro.
2. You choose one of three paths: **The House**, **The Cave** or **The Forest Path**.
3. The location shows a description and a random event.
4. A random enemy appears and the game tells you which weapons beat it.
5. You pick a weapon from a numbered list of 7. The right weapon gains points. A wrong weapon loses points.
6. After each fight you see your result and can choose a new path.
7. When you stop, you can play again or quit and see the final outcome.

## Features

- Three locations, each with its own descriptions, events and enemies
- Random enemies, events and score changes
- Weapon-based combat with a clear win/lose rule per enemy
- Score-based endings: win, lose, or a neutral "game over"
- Input validation: invalid entries get a message instead of crashing
- Short pauses between messages for a storytelling feel
- One function per game step, formatted to PEP 8 conventions

## Locations and enemies

| Location | Enemy | Winning weapons |
|---|---|---|
| House | Thief | Knife, Sword |
| | Ghost | Fire |
| | Dragon | Fire |
| | Giant spider | Axe, Spear |
| | Dangerous dog | Crossbow, Bow |
| Cave | Wild animal | Spear, Crossbow |
| | Bandit | Sword, Knife |
| | Dragon | Fire |
| | Snakes | Fire, Axe |
| Forest path | Tigers | Bow, Spear |
| | Lions | Spear, Bow |
| | Wolves | Axe, Knife |
| | Elephants | Fire |

Weapons: Knife, Sword, Axe, Spear, Crossbow, Bow, Fire.

## Scoring

| Action | Score change |
|---|---|
| Defeat an enemy | +1 to +10 (random) |
| Lose a fight | -1 to -5 (random) |

| Final score | Outcome |
|---|---|
| 10 or more | You win |
| 0 or less | You lose |
| 1 to 9 | Game over (neutral ending) |

## How to run

You need Python 3.6 or newer. There are no external libraries (only `random` and `time`).

```bash
git clone https://github.com/abdalrahman-alwakel/text-adventure-game.git
cd text-adventure-game
python3 adventure_game.py
```

On Windows you can also run `python adventure_game.py`.

## Project structure

```text
text-adventure-game/
├── adventure_game.py   # the whole game
└── README.md
```

## Code overview

| Function | What it does |
|---|---|
| `print_pause(message, delay)` | Prints a message, then waits (2 seconds by default) |
| `display_intro()` | Shows the opening story |
| `display_location_description(location)` | Describes the chosen location |
| `location_event(location)` | Prints a random event for that location |
| `encounter_enemy(location)` | Picks a random enemy and shows the weapons that beat it |
| `choose_weapon(enemy, valid_weapons)` | Lets the player pick a weapon and returns `"success"` or `"failure"` |
| `determine_outcome(score)` | Prints win, lose or game over from the score |
| `play_again(score)` | Asks to replay and resets the score on yes |
| `play_game()` | Main loop: paths, fights, scoring, visited locations |

Techniques used: dictionaries for game data, `random.choice` and `random.randint`, `while` loops for input validation, a set to track visited locations, `try/except` around input, and the `if __name__ == "__main__":` entry point.

## What I learned

- Splitting a program into small functions with one job each
- Keeping game content (enemies, events, descriptions) in dictionaries, apart from the game logic
- Handling user input with validation loops and exception handling
- Using randomness to add replay value

## Known issues and next steps

- [ ] Answering "yes" to "play again" after visiting all three locations ends the game instead of starting a new round
- [ ] Reset the visited locations when a new game starts
- [ ] Fix enemy names that print with a double article (for example "a a dragon")
- [ ] Add an inventory instead of offering all 7 weapons
- [ ] Add a health system next to the score
- [ ] Add unit tests with `unittest` or `pytest`

## Author

**Abdelrahman Ahmed Mohamed Fathallah**, [@abdalrahman-alwakel](https://github.com/abdalrahman-alwakel)
