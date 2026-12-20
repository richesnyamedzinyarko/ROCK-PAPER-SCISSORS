import random
import tkinter as tk
from tkinter import messagebox

# Game choices and emojis for a better UI
CHOICES = {"Rock": "🪨", "Paper": "📄", "Scissors": "✂️"}


class RockPaperScissorsApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Rock Paper Scissors")
    self.root.geometry("420x480")
    self.root.resizable(False, False)
    self.root.configure(bg="#2c3e50")

    self.player_score = 0
    self.computer_score = 0
    self.ties = 0

    self.create_widgets()

  def create_widgets(self):
    # Title
    title_label = tk.Label(
        self.root,
        text="Rock Paper Scissors",
        font=("Helvetica", 22, "bold"),
        bg="#2c3e50",
        fg="#ecf0f1",
    )
    title_label.pack(pady=15)

    # Scoreboard Frame
    score_frame = tk.Frame(self.root, bg="#34495e", bd=2, relief="groove")
    score_frame.pack(pady=10, padx=20, fill="x")

    self.score_label = tk.Label(
        score_frame,
        text="You: 0   |   Ties: 0   |   Computer: 0",
        font=("Helvetica", 13, "bold"),
        bg="#34495e",
        fg="#f1c40f",
    )
    self.score_label.pack(pady=10)

    # Display area for choices
    display_frame = tk.Frame(self.root, bg="#2c3e50")
    display_frame.pack(pady=20)

    self.player_choice_label = tk.Label(
        display_frame,
        text="❓",
        font=("Helvetica", 50),
        bg="#2c3e50",
        fg="white",
    )
    self.player_choice_label.grid(row=0, column=0, padx=30)

    vs_label = tk.Label(
        display_frame,
        text="VS",
        font=("Helvetica", 18, "bold"),
        bg="#2c3e50",
        fg="#95a5a6",
    )
    vs_label.grid(row=0, column=1)

    self.computer_choice_label = tk.Label(
        display_frame,
        text="❓",
        font=("Helvetica", 50),
        bg="#2c3e50",
        fg="white",
    )
    self.computer_choice_label.grid(row=0, column=2, padx=30)

    tk.Label(
        display_frame, text="You", bg="#2c3e50", fg="#bdc3c7", font=("Arial", 11)
    ).grid(row=1, column=0)
    tk.Label(
        display_frame,
        text="Computer",
        bg="#2c3e50",
        fg="#bdc3c7",
        font=("Arial", 11),
    ).grid(row=1, column=2)

    # Result label
    self.result_label = tk.Label(
        self.root,
        text="Choose your move!",
        font=("Helvetica", 16, "bold"),
        bg="#2c3e50",
        fg="#ecf0f1",
    )
    self.result_label.pack(pady=15)

    # Buttons Frame
    button_frame = tk.Frame(self.root, bg="#2c3e50")
    button_frame.pack(pady=10)

    for choice in CHOICES:
      btn = tk.Button(
          button_frame,
          text=f"{CHOICES[choice]} {choice}",
          font=("Helvetica", 12, "bold"),
          width=10,
          bg="#3498db",
          fg="white",
          activebackground="#2980b9",
          cursor="hand2",
          command=lambda c=choice: self.play(c),
      )
      btn.pack(side="left", padx=8)

    # Reset Button
    reset_btn = tk.Button(
        self.root,
        text="Reset Game",
        font=("Helvetica", 11),
        bg="#e74c3c",
        fg="white",
        activebackground="#c0392b",
        width=15,
        cursor="hand2",
        command=self.reset_game,
    )
    reset_btn.pack(pady=25)

  def play(self, player_choice):
    computer_choice = random.choice(list(CHOICES.keys()))

    # Update emojis
    self.player_choice_label.config(text=CHOICES[player_choice])
    self.computer_choice_label.config(text=CHOICES[computer_choice])

    # Determine winner
    if player_choice == computer_choice:
      self.ties += 1
      self.result_label.config(text="It's a Tie!", fg="#f39c12")
    elif (
        (player_choice == "Rock" and computer_choice == "Scissors")
        or (player_choice == "Paper" and computer_choice == "Rock")
        or (player_choice == "Scissors" and computer_choice == "Paper")
    ):
      self.player_score += 1
      self.result_label.config(text="You Win! 🎉", fg="#2ecc71")
    else:
      self.computer_score += 1
      self.result_label.config(text="Computer Wins! 🤖", fg="#e74c3c")

    # Update scoreboard
    self.score_label.config(
        text=(
            f"You: {self.player_score}   |   Ties: {self.ties}   |   Computer:"
            f" {self.computer_score}"
        )
    )

  def reset_game(self):
    self.player_score = 0
    self.computer_score = 0
    self.ties = 0
    self.score_label.config(text="You: 0   |   Ties: 0   |   Computer: 0")
    self.player_choice_label.config(text="❓")
    self.computer_choice_label.config(text="❓")
    self.result_label.config(text="Choose your move!", fg="#ecf0f1")


if __name__ == "__main__":
  root = tk.Tk()
  app = RockPaperScissorsApp(root)
  root.mainloop()
