
import tkinter as tk
import math
import json

history = []

try:
    with open("history.json", "r") as file:
        history = json.load(file)

except FileNotFoundError:
    history = []

history = []

root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x600")
root.resizable(False, False)
root.configure(bg="#202124")

# Display
display = tk.Entry(
    root,
    font=("Arial", 26),
    bg="#303134",
    fg="white",
    insertbackground="white",
    justify="right",
    bd=0
)
display.pack(fill="both", padx=15, pady=20, ipady=15)

# Functions
def button_click(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)


# Percentage
def percentage():
    try:
        value = float(display.get())
        result = value / 100

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ValueError:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# Square root
def square_root():
    try:
        value = float(display.get())

        if value < 0:
            raise ValueError

        result = math.sqrt(value)

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ValueError:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# Square
def square():
    try:
        value = float(display.get())
        result = value ** 2

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ValueError:
        display.delete(0, tk.END)
        display.insert(0, "Error")
   


def calculate():
    try:
        expression = display.get()

        allowed = "0123456789+-*/. "
        if not expression or any(c not in allowed for c in expression):
            raise ValueError

        result = eval(expression, {"__builtins__": {}}, {})

        history.append(f"{expression} = {result}")
        save_history()

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except (ValueError, SyntaxError, ZeroDivisionError, TypeError):
        display.delete(0, tk.END)
        display.insert(0, "Error")

def show_history():

    history_window = tk.Toplevel(root)
    history_window.title("Calculation History")
    history_window.geometry("300x350")
    history_window.configure(bg="#202124")

    tk.Label(
        history_window,
        text="Calculation History",
        font=("Arial", 16, "bold"),
        bg="#202124",
        fg="white"
    ).pack(pady=10)

    history_box = tk.Listbox(
        history_window,
        font=("Arial", 12),
        bg="#303134",
        fg="white",
        width=30,
        height=12
    )

    history_box.pack(padx=10, pady=10, fill="both", expand=True)

    for item in history:
        history_box.insert(tk.END, item)

    if not history:
        history_box.insert(tk.END, "No calculations yet!")

def save_history():
    with open("history.json", "w") as file:
        json.dump(history, file, indent=4)        


# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"],
    ["%", "√", "x²", "^"]
]


for row in buttons:
    frame = tk.Frame(root, bg="#202124")
    frame.pack(expand=True, fill="both", padx=10)

    for char in row:

        color = "#f39c12" if char in "+-*/" else "#3c4043"

        if char == "C":
            color = "#c0392b"
            action = clear

        elif char == "%":
            action = percentage

        elif char == "√":
            action = square_root

        elif char == "x²":
            action = square

        elif char == "^":
            action = lambda: button_click("**")

        else:
            action = lambda x=char: button_click(x)

        tk.Button(
            frame,
            text=char,
            font=("Arial", 18, "bold"),
            bg=color,
            fg="white",
            activebackground="#5f6368",
            activeforeground="white",
            bd=0,
            command=action
        ).pack(side="left", expand=True, fill="both", padx=4, pady=4)


# Equal button
tk.Button(
    root,
    text="=",
    font=("Arial", 20, "bold"),
    bg="#27ae60",
    fg="white",
    bd=0,
    command=calculate
).pack(fill="both", padx=14, pady=12, ipady=8)

tk.Button(
    root,
    text="View History",
    font=("Arial", 12),
    bg="#3c4043",
    fg="white",
    command=show_history
).pack(fill="both", padx=14, pady=5)

# Keyboard support

def keyboard_input(event):

    key = event.keysym

    if key in "0123456789":
        button_click(key)

    elif key in ["plus", "minus", "asterisk", "slash"]:
        operators = {
            "plus": "+",
            "minus": "-",
            "asterisk": "*",
            "slash": "/"
        }
        button_click(operators[key])

    elif key == "period" or key == "decimal":
        button_click(".")

    elif key == "Return":
        calculate()

    elif key == "BackSpace":
        current = display.get()
        display.delete(0, tk.END)
        display.insert(0, current[:-1])

    elif key == "Escape":
        clear()


root.bind("<Key>", keyboard_input)
root.focus_set()

root.mainloop()
