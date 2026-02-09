import tkinter as tk

# Main window
root = tk.Tk()
root.title("Calculator")
root.geometry("400x480")
root.resizable(False, True)

# Entry widget
expression = ""
input_text = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=input_text,
    font=("Arial", 20),
    bd=10,
    relief=tk.RIDGE,
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Functions
def press(key):
    global expression
    expression += str(key)
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set("")

def equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

# Button frame
frame = tk.Frame(root)
frame.pack()

# Button layout
buttons = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
    ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3)
]

# Create buttons
for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(
            frame,
            text=text,
            width=7,
            height=3,
            font=("Arial", 14),
            bg="lightgreen",
            command=equal
        )
    else:
        btn = tk.Button(
            frame,
            text=text,
            width=7,
            height=3,
            font=("Arial", 14),
            command=lambda t=text: press(t)
        )
    btn.grid(row=row, column=col, padx=5, pady=5)

# Clear button
clear_btn = tk.Button(
    root,
    text="C",
    width=30,
    height=2,
    font=("Arial", 14),
    bg="lightcoral",
    command=clear
)
clear_btn.pack(pady=10)

# Start app
root.mainloop()
