import tkinter as tk
import random

backGround = "#0b1d3a"
window = tk.Tk()
window.attributes("-topmost", True)
window.geometry("250x250")
window.configure(bg= backGround)



img = tk.PhotoImage(file="cosmo.png")
img = img.subsample(3, 3)  # Reduce to 1/4 size (change numbers to adjust)

label = tk.Label(window, image=img, bg=backGround)
label.image = img
label.pack()
window.overrideredirect(True)

messages = [
    "🚀 Let's focus for 25 minutes!",
    "🌟 You're doing great!",
    "🪐 One task at a time.",
    "☕ Hydration check!",
    "📚 Knowledge is power!"
]

text_label = tk.Label(
    window,
    bg=backGround,
    text="Hi! I'm Cosmo 👋",
    font=("Helvetica", 12),
    fg="white",
    wraplength=280,
    justify="center"
)
text_label.pack(pady=10)

def motivate():
    text_label.config(text=random.choice(messages))

button = tk.Button(
    window,
    text="✨ Motivate Me",
    command=motivate,
    font=("Helvetica", 11),
    bg="#ffd966"
)
button.pack()

def close_cosmo():
    window.destroy()

    
close_button = tk.Button(
    window,
    text="✖",
    command=close_cosmo,
    bg="#0b1d3a",
    fg="white",
    bd=0
)
close_button.place(x=180, y=240)



window.mainloop()
