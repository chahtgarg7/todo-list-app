import tkinter as tk
from math import sqrt, sin, cos, tan, log, exp, pi, e

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, text)

root = tk.Tk()
root.title("GUI Calculator")
root.geometry("400x500")
root.configure(bg="#f0f0f0")

entry = tk.Entry(root, font=("Arial", 24), bd=10, insertwidth=4, width=14, borderwidth=4, relief="ridge", justify="right")
entry.pack(fill=tk.X, padx=10, pady=20)

buttons = [
    ('C', '#ff9999'), ('√', '#ffff99'), ('π', '#ffff99'), ('/', '#ffcc99'),
    ('7', '#dddddd'), ('8', '#dddddd'), ('9', '#dddddd'), ('*', '#ffcc99'),
    ('4', '#dddddd'), ('5', '#dddddd'), ('6', '#dddddd'), ('-', '#ffcc99'),
    ('1', '#dddddd'), ('2', '#dddddd'), ('3', '#dddddd'), ('+', '#ffcc99'),
    ('0', '#dddddd'), ('.', '#dddddd'), ('=', '#99ff99'), ('log', '#ffff99')
]

frame = tk.Frame(root)
frame.pack()

row = 0
col = 0
for (text, color) in buttons:
    btn = tk.Button(frame, text=text, font=("Arial", 18), padx=20, pady=20, bg=color)
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
    btn.bind("<Button-1>", click)
    col += 1
    if col > 3:
        col = 0
        row += 1

# Make grid expandable
for i in range(4):
    frame.columnconfigure(i, weight=1)
for i in range(row+1):
    frame.rowconfigure(i, weight=1)

root.mainloop()
