import tkinter as tk
from tkinter import ttk

# Create window
root = tk.Tk()
root.title("Welcome App")
root.geometry("500x300")
root.configure(bg="#1e1e2f")

# Center frame
frame = tk.Frame(root, bg="#2b2b45", padx=30, pady=30)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Heading
title = tk.Label(
    frame,
    text="WELCOME JUNIORS 🎉",
    font=("Helvetica", 22, "bold"),
    fg="white",
    bg="#2b2b45"
)
title.pack(pady=15)

# Subtitle
subtitle = tk.Label(
    frame,
    text="Hope you have an amazing journey ahead!",
    font=("Arial", 12),
    fg="#dcdcdc",
    bg="#2b2b45"
)
subtitle.pack(pady=10)

# Button function
def greet():
    message.config(text="✨ Have a great day, Juniors! ✨")

# Stylish button
btn = ttk.Button(frame, text="Click Me", command=greet)
btn.pack(pady=15)

# Message label
message = tk.Label(
    frame,
    text="",
    font=("Arial", 11, "italic"),
    fg="#00ffcc",
    bg="#2b2b45"
)
message.pack()

# Run app
root.mainloop()