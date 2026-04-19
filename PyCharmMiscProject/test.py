import tkinter as tk
from tkinter import messagebox

# -------------------
# Game Variables
# -------------------
current_player = "X"
board = [""] * 9
score_x = 0
score_o = 0

# Colors
BG_COLOR = "#1e1e2f"
BTN_COLOR = "#2e2e3f"
HOVER_COLOR = "#3e3e5f"
X_COLOR = "#4cc9f0"
O_COLOR = "#f72585"
WIN_COLOR = "#90ee90"

# -------------------
# Functions
# -------------------
def check_winner():
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != "":
            animate_win([a, b, c])
            return board[a]
    return None

def animate_win(indices, count=0):
    if count > 5:
        return

    color = WIN_COLOR if count % 2 == 0 else BTN_COLOR

    for i in indices:
        buttons[i].config(bg=color)

    root.after(200, lambda: animate_win(indices, count + 1))

def disable_buttons():
    for btn in buttons:
        btn.config(state="disabled")

def update_score(winner):
    global score_x, score_o

    if winner == "X":
        score_x += 1
    else:
        score_o += 1

    score_label.config(text=f"X: {score_x}  |  O: {score_o}")

def on_click(index):
    global current_player

    if board[index] == "":
        board[index] = current_player

        color = X_COLOR if current_player == "X" else O_COLOR
        buttons[index].config(text=current_player, fg=color, state="disabled")

        winner = check_winner()

        if winner:
            update_score(winner)
            root.after(500, lambda: messagebox.showinfo("Game Over", f"Player {winner} wins!"))
            disable_buttons()
            return

        if "" not in board:
            messagebox.showinfo("Game Over", "It's a draw!")
            return

        current_player = "O" if current_player == "X" else "X"
        turn_label.config(text=f"Player {current_player}'s turn")

def reset_board():
    global current_player, board

    current_player = "X"
    board = [""] * 9
    turn_label.config(text="Player X's turn")

    for btn in buttons:
        btn.config(text="", state="normal", bg=BTN_COLOR)

def reset_all():
    global score_x, score_o
    reset_board()
    score_x = 0
    score_o = 0
    score_label.config(text="X: 0  |  O: 0")

def on_enter(e):
    if e.widget["text"] == "":
        e.widget.config(bg=HOVER_COLOR)

def on_leave(e):
    if e.widget["text"] == "":
        e.widget.config(bg=BTN_COLOR)

# -------------------
# GUI Setup
# -------------------
root = tk.Tk()
root.title("Tic Tac Toe Pro")
root.geometry("320x420")
root.configure(bg=BG_COLOR)

title = tk.Label(root, text="Tic Tac Toe Pro", font=("Arial", 16, "bold"), bg=BG_COLOR, fg="white")
title.pack(pady=5)

score_label = tk.Label(root, text="X: 0  |  O: 0", font=("Arial", 12), bg=BG_COLOR, fg="white")
score_label.pack()

turn_label = tk.Label(root, text="Player X's turn", font=("Arial", 12), bg=BG_COLOR, fg="white")
turn_label.pack(pady=5)

frame = tk.Frame(root, bg=BG_COLOR)
frame.pack()

buttons = []

for i in range(9):
    btn = tk.Button(
        frame,
        text="",
        font=("Arial", 20, "bold"),
        width=5,
        height=2,
        bg=BTN_COLOR,
        fg="white",
        activebackground=HOVER_COLOR,
        command=lambda i=i: on_click(i)
    )
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

    buttons.append(btn)

reset_btn = tk.Button(root, text="Next Round", command=reset_board, bg="#4caf50", fg="white")
reset_btn.pack(pady=5)

reset_all_btn = tk.Button(root, text="Reset Score", command=reset_all, bg="#f44336", fg="white")
reset_all_btn.pack()

root.mainloop()