import random
import tkinter as tk

WIDTH, HEIGHT = 500, 600
# level name: (highest number, attempts, button color)
LEVELS = {
    "Beginner": (10, 5, "#6bff95"),
    "Intermediate": (50, 7, "#ffd93d"),
    "Advanced": (100, 10, "#ff7675"),
}


class TreasureHunt:
    def __init__(self, root):
        self.root = root
        root.title("Treasure Number Hunt")
        root.resizable(False, False)
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                                bg="#10243e", highlightthickness=0)
        self.canvas.pack()
        self.widgets = []
        self.wins = 0
        self.show_menu()

    def clear(self):
        self.canvas.delete("all")
        for widget in self.widgets:
            widget.destroy()
        self.widgets = []

    def text(self, y, message, size=14, color="white"):
        return self.canvas.create_text(
            WIDTH / 2, y, text=message, fill=color, justify="center",
            font=("Arial", size, "bold"))

    def button(self, x, y, label, command, color="#ffd93d", width=14):
        b = tk.Button(self.canvas, text=label, command=command, width=width,
                      font=("Arial", 13, "bold"), highlightbackground=color)
        self.canvas.create_window(x, y, window=b)
        self.widgets.append(b)
        return b

    def show_menu(self):
        self.clear()
        self.text(110, "🏴‍☠️ TREASURE\nNUMBER HUNT 💰", 28, "#ffd93d")
        self.text(230, "Guess the secret code to open the chest!")
        for i, (name, (top, tries, color)) in enumerate(LEVELS.items()):
            self.button(WIDTH / 2, 320 + i * 70,
                        f"{name}: 1-{top}, {tries} tries",
                        lambda n=name: self.start(n), color, 28)
        self.text(560, f"Treasures found: {self.wins}", 13, "#48dbfb")

    def start(self, level):
        self.clear()
        self.level = level
        self.top, self.tries, _ = LEVELS[level]
        self.secret = random.randint(1, self.top)
        self.low, self.high = 1, self.top
        self.over = False

        self.text(35, f"{level} Level", 20, "#ffd93d")
        self.chest = self.text(130, "🔒", 70)
        self.hint = self.text(225, f"Guess a number from 1 to {self.top}", 15)
        self.hearts = self.text(265, "❤" * self.tries, 18, "#ff6b81")
        self.range_text = self.text(305, "", 13, "#48dbfb")
        self.canvas.create_rectangle(50, 325, 450, 345, outline="white")
        self.bar = self.canvas.create_rectangle(
            50, 325, 450, 345, fill="#48dbfb", outline="")
        self.update_range()

        self.entry = tk.Entry(self.canvas, width=6, justify="center",
                              font=("Arial", 22, "bold"))
        self.canvas.create_window(WIDTH / 2, 395, window=self.entry)
        self.widgets.append(self.entry)
        self.entry.bind("<Return>", lambda e: self.check())
        self.entry.focus()

        self.button(WIDTH / 2, 455, "Dig! ⛏", self.check)
        self.button(150, 540, "Play Again", lambda: self.start(self.level))
        self.button(350, 540, "Change Level", self.show_menu)

    def update_range(self):
        # the blue bar shows where the treasure can still be
        step = 400 / self.top
        self.canvas.coords(self.bar, 50 + (self.low - 1) * step, 325,
                           50 + self.high * step, 345)
        self.canvas.itemconfig(
            self.range_text,
            text=f"Treasure is between {self.low} and {self.high}")

    def check(self):
        if self.over:
            return
        try:
            guess = int(self.entry.get())
        except ValueError:
            guess = 0
        self.entry.delete(0, tk.END)

        if not 1 <= guess <= self.top:
            self.say(f"Enter a number from 1 to {self.top}", "white")
            return

        self.tries -= 1
        self.canvas.itemconfig(self.hearts, text="❤" * self.tries)

        if guess == self.secret:
            self.over = True
            self.wins += 1
            self.canvas.itemconfig(self.chest, text="💰")
            self.say("🎉 You found the treasure!", "#6bff95")
            self.confetti()
            return

        if guess < self.secret:
            self.low = max(self.low, guess + 1)
            direction = "Go higher ⬆"
        else:
            self.high = min(self.high, guess - 1)
            direction = "Go lower ⬇"
        self.update_range()

        if self.tries == 0:
            self.over = True
            self.canvas.itemconfig(self.chest, text="💀")
            self.say(f"Out of tries! It was {self.secret}", "#ff7675")
            return

        gap = abs(guess - self.secret) / self.top
        if gap <= 0.1:
            heat, color = "🔥 Hot!", "#ff7675"
        elif gap <= 0.25:
            heat, color = "😊 Warm.", "#ffd93d"
        else:
            heat, color = "❄ Cold.", "#48dbfb"
        self.say(f"{heat} {direction}", color)

    def say(self, message, color):
        self.canvas.itemconfig(self.hint, text=message, fill=color)

    def confetti(self):
        pieces = []
        for _ in range(80):
            x, y = random.randint(0, WIDTH), random.randint(-300, 0)
            color = random.choice(["#ff6b9d", "#ffd93d", "#6bff95", "#48dbfb"])
            pieces.append(self.canvas.create_rectangle(
                x, y, x + 6, y + 10, fill=color, outline=""))

        def fall(frames):
            for piece in pieces:
                self.canvas.move(piece, random.randint(-2, 2), 9)
            if frames > 0:
                self.root.after(30, fall, frames - 1)
            else:
                for piece in pieces:
                    self.canvas.delete(piece)

        fall(100)


if __name__ == "__main__":
    root = tk.Tk()
    TreasureHunt(root)
    root.mainloop()