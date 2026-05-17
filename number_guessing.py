import tkinter as tk
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("400x400")

        self.mode = None
        self.target = 0
        self.current_player = 1
        self.low = 1
        self.high = 100

        self.main_menu()

    # -------- MAIN MENU --------
    def main_menu(self):
        self.clear_screen()

        tk.Label(self.root, text="Number Guessing Game", font=("Arial", 18, "bold")).pack(pady=30)

        tk.Button(self.root, text="Play with AI", width=20, bg="lightblue",
                  command=lambda: self.start_game("AI")).pack(pady=10)

        tk.Button(self.root, text="Play with Player", width=20, bg="lightgreen",
                  command=lambda: self.start_game("PVP")).pack(pady=10)

    # -------- START GAME --------
    def start_game(self, mode):
        self.mode = mode
        self.target = random.randint(1, 100)
        self.current_player = 1
        self.low = 1
        self.high = 100

        self.clear_screen()

        tk.Label(self.root, text="Guess a number (1 - 100)", font=("Arial", 14)).pack(pady=10)

        self.turn_label = tk.Label(self.root, text="Player 1 Turn", font=("Arial", 12))
        self.turn_label.pack()

        self.entry = tk.Entry(self.root, font=("Arial", 12))
        self.entry.pack(pady=10)

        tk.Button(self.root, text="Submit", bg="orange", command=self.player_guess).pack(pady=5)
        tk.Button(self.root, text="Restart", command=lambda: self.start_game(self.mode)).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 12))
        self.result_label.pack(pady=15)

    # -------- PLAYER GUESS --------
    def player_guess(self):
        guess = self.entry.get()

        if not guess.isdigit():
            self.result_label.config(text="Enter a valid number!")
            return

        guess = int(guess)
        self.entry.delete(0, tk.END)

        if guess < self.target:
            self.result_label.config(text=f"{self.get_player()} → Too Low!")
            self.low = max(self.low, guess + 1)
        elif guess > self.target:
            self.result_label.config(text=f"{self.get_player()} → Too High!")
            self.high = min(self.high, guess - 1)
        else:
            self.result_label.config(text=f"🎉 {self.get_player()} Wins!")
            return

        # NEXT TURN
        if self.mode == "PVP":
            self.switch_player()
        else:
            self.root.after(800, self.ai_turn)

    # -------- AI TURN --------
    def ai_turn(self):
        self.turn_label.config(text="AI Turn")

        guess = (self.low + self.high) // 2

        if guess < self.target:
            self.result_label.config(text=f"AI guessed {guess} → Too Low")
            self.low = guess + 1
        elif guess > self.target:
            self.result_label.config(text=f"AI guessed {guess} → Too High")
            self.high = guess - 1
        else:
            self.result_label.config(text=f"🤖 AI Wins! Number was {guess}")
            return

        self.turn_label.config(text="Player Turn")

    # -------- SWITCH PLAYER --------
    def switch_player(self):
        self.current_player = 2 if self.current_player == 1 else 1
        self.turn_label.config(text=f"Player {self.current_player} Turn")

    def get_player(self):
        return f"Player {self.current_player}"

    # -------- CLEAR SCREEN --------
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# -------- RUN --------
if __name__ == "__main__":
    root = tk.Tk()
    app = NumberGuessingGame(root)
    root.mainloop()