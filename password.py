import tkinter as tk
from tkinter import messagebox
import re

# ----------------- Create Main Window -----------------
root = tk.Tk()
root.title("🔒 Cute Password Strength Checker 🔒")
root.geometry("500x350")
root.configure(bg="#0a0a0a")  # dark background for neon effect
root.resizable(False, False)

# ----------------- Fonts & Colors -----------------
label_font = ("Comic Sans MS", 14, "bold")
entry_font = ("Arial", 14)
button_font = ("Arial", 12, "bold")
neon_pink = "#FF00FF"
neon_blue = "#00FFFF"
neon_green = "#39FF14"
neon_yellow = "#FFFF33"
neon_orange = "#FFA500"

# ----------------- Function -----------------
def check_strength():
    password = password_entry.get()

    if len(password) < 6:
        strength = "Weak"
        color = "#FF0000"  # red
    elif len(password) >= 6:
        # check for mix of letters, numbers, special chars
        if (re.search(r"[A-Z]", password) and
            re.search(r"[a-z]", password) and
            re.search(r"[0-9]", password) and
            re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)):
            strength = "Strong"
            color = neon_green
        else:
            strength = "Medium"
            color = neon_orange
    result_label.config(text=f"💖 Strength: {strength} 💖", fg=color)

# ----------------- Widgets -----------------
title_label = tk.Label(root, text="🔒 Cute Password Strength Checker 🔒", bg="#0a0a0a",
                       fg=neon_pink, font=("Comic Sans MS", 18, "bold"))
title_label.pack(pady=20)

# Entry frame
entry_frame = tk.Frame(root, bg="#0a0a0a")
entry_frame.pack(pady=10)

password_label = tk.Label(entry_frame, text="Enter Password:", bg="#0a0a0a", fg=neon_blue, font=label_font)
password_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")

password_entry = tk.Entry(entry_frame, font=entry_font, bg="#1f1f1f", fg=neon_yellow, width=20, justify="center", show="*")
password_entry.grid(row=0, column=1, pady=5)

# Check button
check_button = tk.Button(root, text="✨ Check Strength ✨", font=button_font,
                         bg=neon_pink, fg="#0a0a0a", activebackground=neon_blue,
                         activeforeground="#0a0a0a", relief="raised", bd=5, command=check_strength)
check_button.pack(pady=20)

# Result label
result_label = tk.Label(root, text="", bg="#0a0a0a", fg=neon_yellow, font=("Comic Sans MS", 16, "bold"))
result_label.pack(pady=10)

# Neon button glow animation
def animate_button():
    current_color = check_button.cget("bg")
    if current_color == neon_pink:
        check_button.config(bg=neon_blue)
    else:
        check_button.config(bg=neon_pink)
    root.after(500, animate_button)

animate_button()

# ----------------- Run Application -----------------
root.mainloop()
