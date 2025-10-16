import tkinter as tk
from tkinter import messagebox

# Function to update expression
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

# Function to evaluate expression
def equal_press():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except ZeroDivisionError:
        equation.set("Error")
        expression = ""
        messagebox.showerror("Math Error", "Division by zero is not allowed.")
    except:
        equation.set("Error")
        expression = ""
        messagebox.showerror("Error", "Invalid input")

# Function to clear entry field
def clear():
    global expression
    expression = ""
    equation.set("")

# Main window setup
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x480")
root.configure(bg="#f2f3f4")
root.resizable(False, False)

expression = ""
equation = tk.StringVar()

# Entry field
entry_field = tk.Entry(root, textvariable=equation, font=('Segoe UI', 20), bd=10, insertwidth=2, width=15, borderwidth=4, relief='ridge', justify='right')
entry_field.grid(row=0, column=0, columnspan=4, pady=15, padx=10)

# Button style
button_style = {'padx': 20, 'pady': 20, 'bd': 2, 'fg': 'black', 'font': ('Segoe UI', 14, 'bold')}

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
]

for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(root, text=text, bg="#4CAF50", command=equal_press, **button_style)
    else:
        btn = tk.Button(root, text=text, bg="#dfe6e9", command=lambda t=text: press(t), **button_style)
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

# Clear button
clear_btn = tk.Button(root, text='C', bg="#ff7675", command=clear, **button_style)
clear_btn.grid(row=5, column=0, columnspan=4, sticky="nsew", padx=5, pady=10)

# Make grid responsive
for i in range(5):
    root.rowconfigure(i, weight=1)
    root.columnconfigure(i, weight=1)

root.mainloop()
