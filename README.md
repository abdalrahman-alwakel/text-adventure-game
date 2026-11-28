# 🌲 Enchanted Forest – Text-Based Adventure Game

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Code Style](https://img.shields.io/badge/code%20style-PEP%208-brightgreen)
![Project](https://img.shields.io/badge/Udacity-DECI%20Level%202-02b3e4)

An interactive, console-based adventure game written in Python. The player explores an enchanted forest, faces random enemies, and must choose the right weapon to survive. Every playthrough is different thanks to randomized events, enemies, and scoring.

This was the final project of the **Digital Egypt Cubs Initiative (DECI) – Level Two Nanodegree**, offered by **Udacity** in collaboration with Egypt's **Ministry of Communications and Information Technology (MCIT)**, and it passed Udacity's automated tests and PEP 8 style checks.

---

## 📑 Table of Contents
- [Gameplay](#-gameplay)
- [Features](#-features)
- [Locations & Enemies](#-locations--enemies)
- [Scoring System](#-scoring-system)
- [Sample Run](#-sample-run)
- [Getting Started](#-getting-started)
- [Project Structure](#-project-structure)
- [Code Overview](#-code-overview)
- [What I Learned](#-what-i-learned)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 🎮 Gameplay
1. The game opens with a short story introduction to the Enchanted Forest.
2. You choose one of three paths: **The House**, **The Cave**, or **The Forest Path**.
3. Each location shows its own description and a **random event** (a hidden door, a treasure chest, eerie whispers...).
4. A **random enemy** appears, and the game tells you which weapons can defeat it.
5. You pick a weapon from a numbered list of 7:
   - ✅ Right weapon → you defeat the enemy and **gain points**.
   - ❌ Wrong weapon → you lose the fight and **lose points**.
6. After each fight you see your current result and decide whether to explore a new path.
7. Once all three locations are visited (or you stop), you can **play again** or quit and see your final outcome.

---

## ✨ Features
- **Three explorable locations**, each with its own descriptions, events, and enemies
- **Randomized gameplay**: enemies, events, and score changes are random, so no two games are the same
- **Weapon-based combat** with a clear win/lose rule for every fight
- **Score-based endings**: win, lose, or neutral "game over"
- **Robust input validation**: invalid entries are rejected with a helpful message instead of crashing
- **Play again** option without restarting the program
- **Readable pacing**: messages appear with short delays for a storytelling feel
- **Clean, modular code**: one function per game step, PEP 8 compliant

---

## 🗺️ Locations & Enemies

| Location | Possible enemies | Winning weapons |
|---|---|---|
| 🏠 **House** | Thief | Knife, Sword |
| | Ghost | Fire |
| | Dragon | Fire |
| | Giant spider | Axe, Spear |
| | Dangerous dog | Crossbow, Bow |
| 🕳️ **Cave** | Wild animal | Spear, Crossbow |
| | Bandit | Sword, Knife |
| | Dragon | Fire |
| | Snakes | Fire, Axe |
| 🌳 **Forest Path** | Tigers | Bow, Spear |
| | Lions | Spear, Bow |
| | Wolves | Axe, Knife |
| | Elephants | Fire |

**Available weapons:** Knife, Sword, Axe, Spear, Crossbow, Bow, Fire

---

## 🏆 Scoring System

| Action | Score change |
|---|---|
| Defeat an enemy | **+1 to +10** (random) |
| Lose a fight | **−1 to −5** (random) |

| Final score | Outcome |
|---|---|
| 10 or more | 🎉 **You win!** |
| 0 or less | 💀 **You lose** |
| 1 – 9 | ⏹️ **Game over** (neutral ending) |

---

## 🖥️ Sample Run
```text
Welcome To Enchanted Forest Adventure
You find yourself standing at the edge of a mysterious forest.
...
You now have three options: the house, the cave, and the forest path
What are you going to choose?

Choose your path:
1. The House
2. The Cave
3. The Forest Path
Enter 1, 2, or 3: 2
You are now inside the cave.
You found a hidden treasure chest full of gold.
You have encountered a a dragon in the cave
To defeat the a dragon, you need: Fire
Check the correct entries to win.
1. Knife
2. Sword
3. Axe
4. Spear
5. Crossbow
6. Bow
7. Fire
Enter the number of your weapon choice: 7
You have chosen the Fire.
You defeated the a dragon with your Fire!
Game Over! Your final score is 6.
Choose a new path? (yes/no): yes
```
*(Output varies on every run because enemies, events, and points are random.)*

---

## 🚀 Getting Started

### Requirements
- Python **3.6+** (uses f-strings)
- No external libraries (only the built-in `random` and `time` modules)

### Run the game
```bash
# 1. Clone the repository
git clone https://github.com/Assderyuio/text-adventure-game.git

# 2. Go into the project folder
cd text-adventure-game

# 3. Start the game
python3 adventure_game.py
```
On Windows you can also run: `python adventure_game.py`

---

## 📁 Project Structure
```text
text-adventure-game/
├── adventure_game.py   # The full game
└── README.md           # Project documentation
```

---

## 🧩 Code Overview

| Function | What it does |
|---|---|
| `print_pause(message, delay)` | Prints a message, then waits (default 2 seconds) for story pacing |
| `display_intro()` | Shows the opening story |
| `display_location_description(location)` | Describes the chosen location |
| `location_event(location)` | Prints a random event for that location |
| `encounter_enemy(location)` | Picks a random enemy and shows the weapons that beat it |
| `choose_weapon(enemy, valid_weapons)` | Lets the player pick a weapon and returns `"success"` or `"failure"` |
| `determine_outcome(score)` | Prints win / lose / game-over based on the score |
| `play_again(score)` | Asks to replay and resets the score if yes |
| `play_game()` | Main game loop: paths, fights, scoring, visited locations |

**Key techniques used:** dictionaries for game data, `random.choice` / `random.randint`, `while` loops for input validation, sets to track visited locations, `try/except` for safe input, and the `if __name__ == "__main__":` entry point.

---

## 📚 What I Learned
- Breaking a program into small, reusable **functions** with a single responsibility
- Using **dictionaries** to keep game content (enemies, events, descriptions) separate from game logic
- Handling user input safely with **validation loops** and **exception handling**
- Adding replay value with **randomness**
- Writing clean code that follows the **PEP 8** style guide and passing automated tests

---

## 🔮 Future Improvements
- [ ] Fix: answering "yes" to *play again* after visiting all three locations should start a new round
- [ ] Reset visited locations when a new game starts
- [ ] Fix enemy names that print with a double article (e.g. "a a dragon")
- [ ] Add a player inventory (collect weapons instead of choosing from all 7)
- [ ] Add a health system alongside the score
- [ ] Add difficulty levels and more locations
- [ ] Save high scores to a file
- [ ] Add unit tests with `unittest` or `pytest`

---

## 👤 Author
**Abdelrahman Ahmed Mohamed Fathallah**
- GitHub: [@Assderyuio](https://github.com/Assderyuio)
- Email: alwakelabdelrahman544@gmail.com

⭐ If you enjoyed this project, consider giving the repository a star!
