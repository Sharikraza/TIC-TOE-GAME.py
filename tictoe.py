import tkinter as tk
from tkinter import messagebox

def check_winner():
    global winner
    win_combinations = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for combo in win_combinations:
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
            for i in combo:
                buttons[i].config(bg="GREEN")
            messagebox.showinfo("Tic Tac Toe", f"Player {buttons[combo[0]]['text']} WIN!")
            winner = True
            root.quit()

def button_click(index):
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player
        check_winner()
        toggle_player()

def toggle_player():
    global current_player
    current_player = "O" if current_player == "X" else "X"
    label.config(text=f"Player {current_player}'s turn")

# Main window
root = tk.Tk()
root.title("Tic Tac Toe")

# 🔹 FIX: Set window size
root.geometry("420x480")
root.resizable(False, False)

buttons = []
for i in range(9):
    button = tk.Button(
        root,
        text="",
        font=("Arial", 28),
        width=5,
        height=2,
        command=lambda i=i: button_click(i)
    )
    # 🔹 FIX: Padding added
    button.grid(row=i//3, column=i%3, padx=10, pady=10)
    buttons.append(button)

current_player = "X"
winner = False

label = tk.Label(
    root,
    text=f"Player {current_player}'s turn",
    font=("Arial", 20)
)
label.grid(row=3, column=0, columnspan=3, pady=20)

root.mainloop()
