# ==========================================
# Modern GUI Calculator using Python Tkinter
# Beginner-Friendly Version
# ==========================================

import tkinter as tk
from tkinter import messagebox
import math

# -------------------------------
# Create Main Window
# -------------------------------
root = tk.Tk()
root.title("Python Calculator")
root.geometry("420x600")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# -------------------------------
# Expression Variable
# -------------------------------
expression = tk.StringVar()

# -------------------------------
# Calculator Display
# -------------------------------
display = tk.Entry(
    root,
    textvariable=expression,
    font=("Arial", 24),
    bd=10,
    relief="ridge",
    bg="#2d2d2d",
    fg="white",
    justify="right"
)

display.grid(row=0, column=0, columnspan=5,
             sticky="nsew", padx=10, pady=10, ipady=20)

# -------------------------------
# Functions
# -------------------------------

def button_click(value):
    """Adds clicked value to display"""

    current = expression.get()

    operators = "+-*/%^"

    # Prevent duplicate operators
    if current:
        if current[-1] in operators and value in operators:
            return

    expression.set(current + value)


def clear():
    """Clears display"""
    expression.set("")


def backspace():
    """Deletes last character"""
    current = expression.get()
    expression.set(current[:-1])


def calculate():
    """Evaluates expression safely"""

    try:
        expr = expression.get()

        # Replace symbols with Python operators
        expr = expr.replace("×", "*")
        expr = expr.replace("÷", "/")
        expr = expr.replace("^", "**")

        result = eval(expr)

        expression.set(str(result))

    except ZeroDivisionError:
        messagebox.showerror("Math Error", "Cannot divide by zero.")
        expression.set("")

    except Exception:
        messagebox.showerror("Error", "Invalid Expression.")
        expression.set("")


def square_root():
    """Calculates square root"""

    try:
        num = float(expression.get())

        if num < 0:
            raise ValueError

        result = math.sqrt(num)
        expression.set(str(result))

    except:
        messagebox.showerror("Error", "Invalid input for square root.")


def percentage():
    """Converts number to percentage"""

    try:
        num = float(expression.get())
        expression.set(str(num / 100))

    except:
        messagebox.showerror("Error", "Invalid percentage input.")


# -------------------------------
# Keyboard Support
# -------------------------------

def key_press(event):

    key = event.char

    if key in "0123456789.+-*/":
        button_click(key)

    elif event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        backspace()

    elif event.keysym == "Escape":
        clear()


root.bind("<Key>", key_press)

# -------------------------------
# Button Layout
# -------------------------------

buttons = [

    ("C",1,0,"#d9534f"),
    ("⌫",1,1,"#f0ad4e"),
    ("%",1,2,"#5bc0de"),
    ("√",1,3,"#5bc0de"),
    ("÷",1,4,"#ff9500"),

    ("7",2,0,"#3a3a3a"),
    ("8",2,1,"#3a3a3a"),
    ("9",2,2,"#3a3a3a"),
    ("^",2,3,"#ff9500"),
    ("×",2,4,"#ff9500"),

    ("4",3,0,"#3a3a3a"),
    ("5",3,1,"#3a3a3a"),
    ("6",3,2,"#3a3a3a"),
    ("-",3,3,"#ff9500"),
    ("+",3,4,"#ff9500"),

    ("1",4,0,"#3a3a3a"),
    ("2",4,1,"#3a3a3a"),
    ("3",4,2,"#3a3a3a"),
    ("=",4,3,"#28a745"),

    ("0",5,0,"#3a3a3a"),
    (".",5,1,"#3a3a3a")
]

# -------------------------------
# Create Buttons
# -------------------------------

for (text, row, col, color) in buttons:

    # Decide command for each button
    if text == "=":
        cmd = calculate

    elif text == "C":
        cmd = clear

    elif text == "⌫":
        cmd = backspace

    elif text == "√":
        cmd = square_root

    elif text == "%":
        cmd = percentage

    else:
        cmd = lambda t=text: button_click(t)

    btn = tk.Button(
        root,
        text=text,
        command=cmd,
        font=("Arial",18,"bold"),
        bg=color,
        fg="white",
        relief="ridge",
        activebackground="#555"
    )

    # Make "=" button wider
    if text == "=":
        btn.grid(row=row, column=col,
                 columnspan=2,
                 sticky="nsew",
                 padx=5, pady=5)

    else:
        btn.grid(row=row, column=col,
                 sticky="nsew",
                 padx=5, pady=5)

# -------------------------------
# Responsive Layout
# -------------------------------

for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for j in range(5):
    root.grid_columnconfigure(j, weight=1)

# -------------------------------
# Run Application
# -------------------------------

root.mainloop()