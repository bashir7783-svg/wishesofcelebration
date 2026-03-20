import tkinter as tk
import random

root = tk.Tk()
root.title("Eid Mubarak")
root.geometry("600x400")
root.configure(bg="black")

canvas = tk.Canvas(root, bg="black")
canvas.pack(fill="both", expand=True)

# Text
text = canvas.create_text(
    300, 200,
    text="Eid Mubarak 🌙",
    font=("Arial", 30, "bold"),
    fill="gold"
)

# Animate color change
colors = ["red", "yellow", "green", "cyan", "pink", "orange"]

def animate_text():
    canvas.itemconfig(text, fill=random.choice(colors))
    root.after(500, animate_text)

# Floating circles
circles = []

for i in range(20):
    x = random.randint(0, 600)
    y = random.randint(0, 400)
    r = random.randint(10, 30)

    circle = canvas.create_oval(x, y, x+r, y+r, fill=random.choice(colors), outline="")
    circles.append(circle)

def move_circles():
    for c in circles:
        canvas.move(c, 0, -2)
        pos = canvas.coords(c)
        if pos[3] < 0:
            canvas.move(c, 0, 400)
    root.after(50, move_circles)

animate_text()
move_circles()

root.mainloop()