import random
import tkinter as tk

secret_number = 0
attempts = 0


def start_new_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    feedback_var.set("1 dekhi 100 samma ko number guess garnuhos.")
    attempts_var.set("Attempts: 0")
    guess_entry.delete(0, tk.END)
    guess_entry.focus()


def check_guess(event=None):
    global attempts
    raw = guess_entry.get().strip()
    if not raw:
        feedback_var.set("Pahila number lekhnuhos.")
        return

    try:
        guess = int(raw)
    except ValueError:
        feedback_var.set("Kripaya pura number (integer) matra lekhnuhos.")
        guess_entry.delete(0, tk.END)
        return

    attempts += 1
    attempts_var.set(f"Attempts: {attempts}")

    if guess < 1 or guess > 100:
        feedback_var.set("1 ra 100 ko bich ma hunu parchha.")
    elif guess < secret_number:
        feedback_var.set("Thorai sano bhayo! Alik thulo number try garnuhos.")
    elif guess > secret_number:
        feedback_var.set("Thorai thulo bhayo! Alik sano number try garnuhos.")
    else:
        feedback_var.set(f"Badhai chha! {attempts} attempts ma milayo.")

    guess_entry.delete(0, tk.END)


# Main Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("360x240")

feedback_var = tk.StringVar()
attempts_var = tk.StringVar()

title_label = tk.Label(root, text="Number Guessing Game (1 - 100)", font=("Arial", 14))
title_label.pack(pady=(15, 5))

feedback_label = tk.Label(root, textvariable=feedback_var, font=("Arial", 11), wraplength=320)
feedback_label.pack(pady=8)

guess_entry = tk.Entry(root, font=("Arial", 16), justify="center", width=12)
guess_entry.pack(pady=6)
guess_entry.bind("<Return>", check_guess)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

guess_btn = tk.Button(btn_frame, text="Guess", font=("Arial", 12), command=check_guess)
guess_btn.pack(side=tk.LEFT, padx=6)

restart_btn = tk.Button(btn_frame, text="New Game", font=("Arial", 12), command=start_new_game)
restart_btn.pack(side=tk.LEFT, padx=6)

attempts_label = tk.Label(root, textvariable=attempts_var, font=("Arial", 11))
attempts_label.pack(pady=5)

start_new_game()
root.mainloop()