import tkinter as tk
from tkinter import messagebox

board = [" " for _ in range(9)]
human = "X"
ai = "O"

buttons = []

# Check winner and return winning combination
def check_winner(player):
    win_positions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return pos
    return None


def is_draw():
    return " " not in board


# Highlight winning line
def highlight_winner(combo):
    for i in combo:
        buttons[i].config(bg="lightgreen")


# Minimax AI
def minimax(is_maximizing):

    if check_winner(ai):
        return 1
    if check_winner(human):
        return -1
    if is_draw():
        return 0

    if is_maximizing:
        best = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = ai
                score = minimax(False)
                board[i] = " "
                best = max(score, best)
        return best
    else:
        best = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = human
                score = minimax(True)
                board[i] = " "
                best = min(score, best)
        return best


def ai_move():

    best_score = -100
    move = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = ai
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = ai
    buttons[move]["text"] = ai

    combo = check_winner(ai)

    if combo:
        highlight_winner(combo)
        end_game("🤖 AI Wins!")

    elif is_draw():
        end_game("It's a Draw!")


def player_move(i):

    if board[i] == " ":
        board[i] = human
        buttons[i]["text"] = human

        combo = check_winner(human)

        if combo:
            highlight_winner(combo)
            end_game("🎉 You Win!")
            return

        if is_draw():
            end_game("It's a Draw!")
            return

        ai_move()


def disable_buttons():
    for b in buttons:
        b.config(state="disabled")


def reset_game():

    global board
    board = [" " for _ in range(9)]

    for b in buttons:
        b.config(text=" ", state="normal", bg="SystemButtonFace")

    status.config(text="Your Turn")


def end_game(message):

    disable_buttons()

    play_again = messagebox.askyesno("Game Over", message + "\n\nPlay again?")

    if play_again:
        reset_game()
    else:
        window.destroy()


# GUI Window
window = tk.Tk()
window.title("AI Tic Tac Toe - Minimax Agent")

frame = tk.Frame(window)
frame.pack()

for i in range(9):
    button = tk.Button(frame, text=" ", font=("Arial", 25), width=5, height=2,
                       command=lambda i=i: player_move(i))
    button.grid(row=i//3, column=i%3)
    buttons.append(button)

status = tk.Label(window, text="Your Turn", font=("Arial", 14))
status.pack()

restart = tk.Button(window, text="Restart Game", command=reset_game)
restart.pack()

window.mainloop()
