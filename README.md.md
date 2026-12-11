# 🎯 Number Guessing Game

A clean, lightweight command-line game built with Python 3 where players try to deduce a randomly generated secret number between **1 and 100** using smart hints and minimal attempts.

---

## ✨ Features

- **Random Number Generation:** Picks a fresh secret number between `1` and `100` every round using Python's built-in `random` module.
- **Real-Time Hints:** Guides the player closer to the target with `"Too High!"` and `"Too Low!"` feedback.
- **Attempt Counter:** Tracks and displays the total number of guesses taken once the player wins.
- **Input Validation:** Safely handles non-numeric entries and out-of-range numbers without crashing.
- **Zero External Dependencies:** Runs out of the box using only Python's standard library.

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.6+ | Core application logic |
| **Randomization** | `random` module | Secret number generation (`1–100`) |
| **Control Flow** | `while` loop & `if/elif/else` | Game loop and guess comparison |
| **I/O & Validation** | `input()` & `print()` | Interactive CLI prompts and safe parsing |

---

## 🚀 Getting Started

### Prerequisites

Ensure you have **Python 3** installed on your system:

```bash
python --version
```

### Installation & Setup

1. **Clone or download** the project folder to your local machine.
2. *(Optional)* Verify dependencies via `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the game:**
   ```bash
   python number_guessing_game.py
   ```

---

## 🎮 Gameplay Preview

```text
=== Welcome to the Number Guessing Game ===
I have selected a number between 1 and 100. Can you guess it?

Enter your guess (1-100): 50
Too Low!

Enter your guess (1-100): 75
Too High!

Enter your guess (1-100): 63
Congratulations! You guessed the correct number (63).
Total attempts taken: 3
```

---

## 📂 Project Structure

```text
number-guessing-game/
├── number_guessing_game.py   # Main game script
├── requirements.txt          # Project dependencies (standard library only)
└── README.md                 # Project documentation
```

---

## 💡 Future Enhancements

- [ ] Add difficulty tiers (*Easy: 1–50*, *Medium: 1–100*, *Hard: 1–500*)
- [ ] Add a maximum attempt limit mode
- [ ] Track high scores / best attempts across rounds
- [ ] Add a replay prompt (`Play again? [y/n]`)