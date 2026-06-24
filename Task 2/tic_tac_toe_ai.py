"""
Tic-Tac-Toe AI - CodSoft Internship Task 2
==========================================
AI Agent using Minimax Algorithm with Alpha-Beta Pruning
Author: [Your Name]
"""

import tkinter as tk
from tkinter import messagebox, font
import time


# ─────────────────────────────────────────
#  GAME LOGIC
# ─────────────────────────────────────────

def create_board():
    """Return an empty 3x3 board as a list of 9 elements."""
    return [" "] * 9


def get_available_moves(board):
    """Return indices of empty cells."""
    return [i for i, cell in enumerate(board) if cell == " "]


def check_winner(board, player):
    """Return True if the given player has won."""
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6),              # diagonals
    ]
    return any(board[a] == board[b] == board[c] == player for a, b, c in wins)


def is_board_full(board):
    """Return True if no empty cells remain."""
    return " " not in board


def get_game_state(board):
    """
    Return the current state of the game:
      'X_wins', 'O_wins', 'draw', or 'ongoing'
    """
    if check_winner(board, "X"):
        return "X_wins"
    if check_winner(board, "O"):
        return "O_wins"
    if is_board_full(board):
        return "draw"
    return "ongoing"


def get_winning_cells(board, player):
    """Return the three winning cell indices if player has won, else None."""
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]
    for combo in wins:
        a, b, c = combo
        if board[a] == board[b] == board[c] == player:
            return combo
    return None


# ─────────────────────────────────────────
#  MINIMAX WITH ALPHA-BETA PRUNING
# ─────────────────────────────────────────

def minimax(board, depth, is_maximizing, alpha, beta):
    """
    Minimax algorithm with Alpha-Beta Pruning.
    AI  = "O" (maximizer)
    Human = "X" (minimizer)
    """
    state = get_game_state(board)
    if state == "O_wins":
        return 10 - depth   # AI wins sooner = better score
    if state == "X_wins":
        return depth - 10   # Human wins sooner = worse score
    if state == "draw":
        return 0

    moves = get_available_moves(board)

    if is_maximizing:
        best_score = -1000
        for move in moves:
            board[move] = "O"
            score = minimax(board, depth + 1, False, alpha, beta)
            board[move] = " "
            best_score = max(best_score, score)
            alpha = max(alpha, score)
            if beta <= alpha:
                break   # Beta cut-off (pruning)
        return best_score
    else:
        best_score = 1000
        for move in moves:
            board[move] = "X"
            score = minimax(board, depth + 1, True, alpha, beta)
            board[move] = " "
            best_score = min(best_score, score)
            beta = min(beta, score)
            if beta <= alpha:
                break   # Alpha cut-off (pruning)
        return best_score


def get_best_move(board):
    """Return the index of the best move for the AI ("O")."""
    best_score = -1000
    best_move = None
    for move in get_available_moves(board):
        board[move] = "O"
        score = minimax(board, 0, False, -1000, 1000)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_move = move
    return best_move


# ─────────────────────────────────────────
#  GUI
# ─────────────────────────────────────────

class TicTacToeGUI:
    # Colour palette
    BG          = "#1a1a2e"
    PANEL_BG    = "#16213e"
    CELL_BG     = "#0f3460"
    CELL_HOVER  = "#1a4a7a"
    X_COLOR     = "#e94560"
    O_COLOR     = "#00d4aa"
    WIN_COLOR   = "#f5a623"
    TEXT_COLOR  = "#eaeaea"
    BTN_COLOR   = "#e94560"
    BTN_HOVER   = "#c73652"
    DRAW_COLOR  = "#a0a0a0"

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe AI  |  CodSoft Internship – Task 2")
        self.root.resizable(False, False)
        self.root.configure(bg=self.BG)

        self.board = create_board()
        self.game_over = False
        self.human = "X"
        self.ai = "O"
        self.scores = {"X": 0, "O": 0, "Draw": 0}

        self._build_fonts()
        self._build_ui()

    # ── Fonts ──────────────────────────────

    def _build_fonts(self):
        self.font_title  = font.Font(family="Helvetica", size=18, weight="bold")
        self.font_cell   = font.Font(family="Helvetica", size=42, weight="bold")
        self.font_status = font.Font(family="Helvetica", size=13)
        self.font_score  = font.Font(family="Helvetica", size=12, weight="bold")
        self.font_btn    = font.Font(family="Helvetica", size=11, weight="bold")
        self.font_info   = font.Font(family="Helvetica", size=10)

    # ── UI Layout ──────────────────────────

    def _build_ui(self):
        # ── Title
        tk.Label(
            self.root, text="Tic-Tac-Toe AI",
            font=self.font_title, bg=self.BG, fg=self.TEXT_COLOR
        ).pack(pady=(20, 2))

        tk.Label(
            self.root,
            text="CodSoft Internship  •  Task 2  •  Minimax + Alpha-Beta Pruning",
            font=self.font_info, bg=self.BG, fg="#888888"
        ).pack(pady=(0, 10))

        # ── Scoreboard
        score_frame = tk.Frame(self.root, bg=self.PANEL_BG, padx=20, pady=8)
        score_frame.pack(padx=30, fill="x")

        for label, key, color in [
            ("You (X)", "X", self.X_COLOR),
            ("Draw", "Draw", self.DRAW_COLOR),
            ("AI  (O)", "O", self.O_COLOR),
        ]:
            col = tk.Frame(score_frame, bg=self.PANEL_BG)
            col.pack(side="left", expand=True)
            tk.Label(col, text=label, font=self.font_score,
                     bg=self.PANEL_BG, fg=color).pack()
            lbl = tk.Label(col, text="0", font=self.font_title,
                           bg=self.PANEL_BG, fg=color)
            lbl.pack()
            setattr(self, f"score_lbl_{key.lower() if key!='Draw' else 'draw'}", lbl)

        # ── Status bar
        self.status_var = tk.StringVar(value="Your turn! You are X")
        tk.Label(
            self.root, textvariable=self.status_var,
            font=self.font_status, bg=self.BG, fg=self.TEXT_COLOR
        ).pack(pady=10)

        # ── Board grid
        board_frame = tk.Frame(self.root, bg="#0a0a1a", padx=4, pady=4)
        board_frame.pack(padx=30)

        self.buttons = []
        for i in range(9):
            row, col = divmod(i, 3)
            btn = tk.Button(
                board_frame,
                text=" ", font=self.font_cell,
                width=3, height=1,
                bg=self.CELL_BG, fg=self.TEXT_COLOR,
                activebackground=self.CELL_HOVER,
                activeforeground=self.TEXT_COLOR,
                relief="flat", bd=0, cursor="hand2",
                command=lambda idx=i: self._human_move(idx)
            )
            btn.grid(row=row, column=col, padx=3, pady=3, ipadx=10, ipady=10)
            btn.bind("<Enter>", lambda e, b=btn: self._on_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self._on_hover(b, False))
            self.buttons.append(btn)

        # ── Buttons row
        ctrl = tk.Frame(self.root, bg=self.BG)
        ctrl.pack(pady=16)

        tk.Button(
            ctrl, text="New Game", font=self.font_btn,
            bg=self.BTN_COLOR, fg="white", relief="flat", padx=20, pady=8,
            cursor="hand2", command=self._new_game,
            activebackground=self.BTN_HOVER, activeforeground="white"
        ).pack(side="left", padx=8)

        tk.Button(
            ctrl, text="Reset Scores", font=self.font_btn,
            bg="#555", fg="white", relief="flat", padx=20, pady=8,
            cursor="hand2", command=self._reset_scores,
            activebackground="#777", activeforeground="white"
        ).pack(side="left", padx=8)

        # ── Footer info
        tk.Label(
            self.root,
            text="AI uses Minimax + Alpha-Beta Pruning  •  AI is unbeatable!",
            font=self.font_info, bg=self.BG, fg="#555555"
        ).pack(pady=(0, 18))

    # ── Hover effect ───────────────────────

    def _on_hover(self, btn, entering):
        if btn["text"] == " " and not self.game_over:
            btn.configure(bg=self.CELL_HOVER if entering else self.CELL_BG)

    # ── Human move ─────────────────────────

    def _human_move(self, idx):
        if self.game_over or self.board[idx] != " ":
            return

        self.board[idx] = self.human
        self.buttons[idx].configure(
            text=self.human, fg=self.X_COLOR,
            state="disabled", disabledforeground=self.X_COLOR
        )

        if self._check_end():
            return

        self.status_var.set("AI is thinking…")
        self.root.update()
        self.root.after(300, self._ai_move)   # small delay for UX

    # ── AI move ────────────────────────────

    def _ai_move(self):
        move = get_best_move(self.board)
        if move is None:
            return

        self.board[move] = self.ai
        self.buttons[move].configure(
            text=self.ai, fg=self.O_COLOR,
            state="disabled", disabledforeground=self.O_COLOR
        )
        self._check_end()

    # ── End-of-game check ──────────────────

    def _check_end(self):
        state = get_game_state(self.board)

        if state == "X_wins":
            cells = get_winning_cells(self.board, "X")
            self._highlight_win(cells, self.X_COLOR)
            self.scores["X"] += 1
            self._update_scores()
            self.status_var.set("🎉  You won! Congratulations!")
            self.game_over = True
            return True

        if state == "O_wins":
            cells = get_winning_cells(self.board, "O")
            self._highlight_win(cells, self.O_COLOR)
            self.scores["O"] += 1
            self._update_scores()
            self.status_var.set("🤖  AI wins! Better luck next time.")
            self.game_over = True
            return True

        if state == "draw":
            self.scores["Draw"] += 1
            self._update_scores()
            self.status_var.set("🤝  It's a draw!")
            self._highlight_draw()
            self.game_over = True
            return True

        self.status_var.set("Your turn! You are X")
        return False

    # ── Visual helpers ─────────────────────

    def _highlight_win(self, cells, color):
        for idx in cells:
            self.buttons[idx].configure(bg=self.WIN_COLOR, disabledforeground="#1a1a2e")

    def _highlight_draw(self):
        for btn in self.buttons:
            btn.configure(bg="#2a2a3e")

    def _update_scores(self):
        self.score_lbl_x.configure(text=str(self.scores["X"]))
        self.score_lbl_o.configure(text=str(self.scores["O"]))
        self.score_lbl_draw.configure(text=str(self.scores["Draw"]))

    # ── Reset ──────────────────────────────

    def _new_game(self):
        self.board = create_board()
        self.game_over = False
        for btn in self.buttons:
            btn.configure(
                text=" ", bg=self.CELL_BG,
                state="normal", fg=self.TEXT_COLOR
            )
        self.status_var.set("Your turn! You are X")

    def _reset_scores(self):
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self._update_scores()
        self._new_game()


# ─────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()
