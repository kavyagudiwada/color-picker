import tkinter as tk
from tkinter import colorchooser

def pick_color():
    color = colorchooser.askcolor()[1]
    if color:
        root.config(bg=color)
        label.config(text=f"Selected Color: {color}", bg=color)

root = tk.Tk()
root.title("Color Picker")
root.geometry("400x300")

btn = tk.Button(root, text="Pick a Color", command=pick_color)
btn.pack(pady=20)

label = tk.Label(root, text="Selected Color: None")
label.pack(pady=20)

root.mainloop()


