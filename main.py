from tkinter import Tk, Button, messagebox
import random

# Create window
root = Tk()
root.title("Tic Tac Toe")

buttons = []

# Check winner
def check_winner():
    win = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for combo in win:
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
            messagebox.showinfo("Game Over", buttons[combo[0]]["text"] + " Wins!")
            root.destroy()

# Computer move
def computer_turn():
    empty = [i for i in range(9) if buttons[i]["text"] == ""]
    if empty:
        choice = random.choice(empty)
        buttons[choice]["text"] = "O"
        check_winner()

# Player click
def click(i):
    if buttons[i]["text"] == "":
        buttons[i]["text"] = "X"
        check_winner()
        computer_turn()

# Create buttons
for i in range(9):
    btn = Button(root, text="", width=10, height=4,
                 command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()
