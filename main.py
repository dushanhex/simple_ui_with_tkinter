import tkinter as tk
from tkinter import messagebox

def on_button_click():
    name = entry.get()
    messagebox.showinfo("Greenting", f"Hello, {name}!")

# Main window
window = tk.Tk()
window.title("Simple UI")
window.geometry("300x200")

# Add a label
label = tk.Label(window, text = "Enter your name:", font= ("Arial", 12))
label.pack(pady=20)

# Add a text input
entry = tk.Entry(window, width=30)
entry.pack(pady=10)

# Add a button
button = tk.Button(window, text="Greet Me", command = on_button_click)
button.pack(pady=10)

window.mainloop()