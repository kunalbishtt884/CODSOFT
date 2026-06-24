# Task 2: Tic-Tac-Toe AI — CodSoft Internship

## Overview
An AI agent that plays Tic-Tac-Toe against a human player using the **Minimax algorithm with Alpha-Beta Pruning**, making it completely unbeatable.

---

## Technologies Used
- **Python 3** (standard library only — no pip installs needed)
- **tkinter** — GUI framework (built into Python)
- **Minimax + Alpha-Beta Pruning** — AI decision algorithm

---

## How to Run

### Prerequisites
- Python 3.x installed ([Download](https://www.python.org/downloads/))
- `tkinter` is included with Python by default

### Steps
```bash
# 1. Clone the repo (or navigate to the folder)
cd CODSOFT

# 2. Run the game
python tic_tac_toe_ai.py
```

---

## How It Works

### Minimax Algorithm
Minimax is a recursive decision-making algorithm used in two-player games.
- It explores all possible future game states
- The **AI (O) tries to maximize** its score
- The **Human (X) tries to minimize** the AI's score
- The AI always picks the move with the best outcome

### Alpha-Beta Pruning
An optimization on top of Minimax:
- Keeps track of `alpha` (best score for maximizer) and `beta` (best score for minimizer)
- **Prunes** (skips) branches that cannot influence the final decision
- Significantly reduces computation without changing the result

### Score Function
| Outcome | Score |
|---------|-------|
| AI wins | `+10 - depth` (winning sooner is better) |
| Human wins | `depth - 10` (losing sooner is worse) |
| Draw | `0` |

---

## Features
- ✅ Unbeatable AI using Minimax + Alpha-Beta Pruning
- ✅ Clean dark-themed GUI with tkinter
- ✅ Highlighted winning combination
- ✅ Score tracking across multiple games
- ✅ New Game and Reset Scores buttons
- ✅ Hover effects on board cells

---

## Game Rules
1. You play as **X**, AI plays as **O**
2. Take turns placing your mark on a 3×3 grid
3. First to get 3 in a row (horizontally, vertically, or diagonally) wins
4. If all cells are filled with no winner, it's a **Draw**

---

## Project Structure
```
CODSOFT/
└── Task2_TicTacToe/
    ├── tic_tac_toe_ai.py   # Main game file
    └── README.md           # This file
```

---

## Author
**[Your Name]**  
CodSoft AI Internship — Task 2
