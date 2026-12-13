import tkinter as tk

# Button press garda display ma number/operator thapne
def press(key):
    current = display_var.get()
    if current in ("Error", "Cannot divide by 0"):
        display_var.set(str(key))
    else:
        display_var.set(current + str(key))

# Purai display clear garne
def clear():
    display_var.set("")

# Ek character delete garne (Backspace)
def backspace():
    current = display_var.get()
    if current in ("Error", "Cannot divide by 0"):
        display_var.set("")
    else:
        display_var.set(current[:-1])

# Hisab (Calculate) garne
def calculate(event=None):
    try:
        expression = display_var.get()
        if not expression:
            return
        result = eval(expression)
        # Whole number bhaye .0 hataune (e.g., 5.0 -> 5)
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        display_var.set(str(result))
    except ZeroDivisionError:
        display_var.set("Cannot divide by 0")
    except Exception:
        display_var.set("Error")

# Keyboard bata type garda chalne banaune
def key_input(event):
    char = event.char
    if char in "0123456789+-*/.":
        press(char)
    elif event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        backspace()
    elif event.keysym == "Escape":
        clear()

# Main Window Setup
root = tk.Tk()
root.title("Calculator")
root.geometry("320x450")
root.resizable(False, False)
root.configure(bg="#1e1e2e")

display_var = tk.StringVar()

# Display Screen
entry = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 24, "bold"),
    bd=0,
    bg="#181825",
    fg="#ffffff",
    justify="right",
    state="readonly",
    readonlybackground="#181825"
)
entry.grid(row=0, column=0, columnspan=4, padx=15, pady=20, ipady=15, sticky="nsew")

# Buttons Layout: (Text, Row, Column, Colspan, Color)
buttons = [
    ("C",  1, 0, 2, "#fab387"), ("⌫", 1, 2, 1, "#f38ba8"), ("/", 1, 3, 1, "#89b4fa"),
    ("7",  2, 0, 1, "#313244"), ("8", 2, 1, 1, "#313244"), ("9", 2, 2, 1, "#313244"), ("*", 2, 3, 1, "#89b4fa"),
    ("4",  3, 0, 1, "#313244"), ("5", 3, 1, 1, "#313244"), ("6", 3, 2, 1, "#313244"), ("-", 3, 3, 1, "#89b4fa"),
    ("1",  4, 0, 1, "#313244"), ("2", 4, 1, 1, "#313244"), ("3", 4, 2, 1, "#313244"), ("+", 4, 3, 1, "#89b4fa"),
    ("0",  5, 0, 2, "#313244"), (".", 5, 2, 1, "#313244"), ("=", 5, 3, 1, "#a6e3a1"),
]

for (text, row, col, span, bg_color) in buttons:
    fg_color = "#11111b" if bg_color != "#313244" else "#ffffff"
    
    if text == "=":
        cmd = calculate
    elif text == "C":
        cmd = clear
    elif text == "⌫":
        cmd = backspace
    else:
        cmd = lambda t=text: press(t)

    btn = tk.Button(
        root,
        text=text,
        font=("Arial", 16, "bold"),
        bg=bg_color,
        fg=fg_color,
        activebackground="#585b70",
        bd=0,
        command=cmd
    )
    btn.grid(row=row, column=col, columnspan=span, padx=5, pady=5, sticky="nsew")

# Sabai row ra column lai barabar size dine
for i in range(1, 6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

# Keyboard bind garne
root.bind("<Key>", key_input)

root.mainloop()