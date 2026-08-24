import tkinter as tk
import random

# Main Application Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x300")

# Global variables
number = None
attempts_left = 0

# Function to start the game
def start_game(level):
    global number, attempts_left
    if level == "Easy":
        number = random.randint(1, 10)
        attempts_left = 5
    elif level == "Medium":
        number = random.randint(1, 50)
        attempts_left = 7
    else:  # Hard
        number = random.randint(1, 100)
        attempts_left = 10
    
    result_label.config(text=f"Game started! You have {attempts_left} attempts.")
    guess_entry.delete(0, tk.END)

# Function to check guess
def check_guess():
    global number, attempts_left
    try:
        guess = int(guess_entry.get())
    except ValueError:
        result_label.config(text="Please enter a valid number!")
        return
    
    if attempts_left > 0:
        attempts_left -= 1
        if guess == number:
            result_label.config(text=f"🎉 Correct! The number was {number}.")
        elif guess < number:
            result_label.config(text=f"Too low! Attempts left: {attempts_left}")
        else:
            result_label.config(text=f"Too high! Attempts left: {attempts_left}")
    else:
        result_label.config(text=f"😢 Out of attempts! The number was {number}.")

# Difficulty Buttons
easy_btn = tk.Button(root, text="Easy (1-10)", command=lambda: start_game("Easy"))
easy_btn.pack(pady=5)

medium_btn = tk.Button(root, text="Medium (1-50)", command=lambda: start_game("Medium"))
medium_btn.pack(pady=5)

hard_btn = tk.Button(root, text="Hard (1-100)", command=lambda: start_game("Hard"))
hard_btn.pack(pady=5)

# Guess Entry
guess_entry = tk.Entry(root, font=("Arial", 14))
guess_entry.pack(pady=10)

# Submit Button
submit_btn = tk.Button(root, text="Submit Guess", command=check_guess)
submit_btn.pack(pady=5)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

# Run the application
root.mainloop()
