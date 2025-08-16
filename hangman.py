import tkinter as tk
import random
from nltk.corpus import words
import nltk
nltk.download('words')

def get_new_word():
    word_list = [w.lower() for w in words.words() if w.isalpha() and len(w) >= 4]
    return random.choice(word_list)

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman")
        self.root.configure(bg="#7FDBFF")

        self.max_chances = 10
        self.chances = self.max_chances
        self.alphabets = 'abcdefghijklmnopqrstuvwxyz'
        self.buttons = {}
        self.word = ''
        self.guessed = set()
        self.incorrect = set()

        self.word_var = tk.StringVar()
        self.status_var = tk.StringVar()
        self.result_var = tk.StringVar()

        tk.Label(root, text="HANGMAN!", font=('Arial Black', 28), bg="#7FDBFF", fg="#001f3f").pack(pady=10)
        tk.Label(root, textvariable=self.word_var, font=('Consolas', 26), bg="#7FDBFF").pack(pady=14)
        tk.Label(root, textvariable=self.status_var, font=('Arial', 14), bg="#7FDBFF").pack(pady=3)
        tk.Label(root, textvariable=self.result_var, font=('Arial', 12), bg="#7FDBFF", fg="#FF4136").pack(pady=4)

        self.canvas = tk.Canvas(root, width=250, height=300, bg="#BCE5FF", highlightthickness=0)
        self.canvas.pack(pady=10)

        btn_frame = tk.Frame(root, bg="#7FDBFF")
        btn_frame.pack(pady=4)
        self.start_btn = tk.Button(btn_frame, text="Start", font=('Arial', 15),
                                   bg="#FFDC00", command=self.start_game)
        self.start_btn.grid(row=0, column=0, padx=10)
        self.reset_btn = tk.Button(btn_frame, text="Reset", font=('Arial', 15),
                                   bg="#FF851B", command=self.reset_game, state='disabled')
        self.reset_btn.grid(row=0, column=1, padx=10)

        self.alph_frame = tk.Frame(root, bg="#7FDBFF")
        self.alph_frame.pack(pady=8)

        self.create_alpha_buttons()
        self.clear_canvas()
        self.update_display(initial=True)

    def create_alpha_buttons(self):
        # Remove old buttons if any
        for widget in self.alph_frame.winfo_children():
            widget.destroy()
        self.buttons.clear()

        # Create alphabet buttons
        for i, letter in enumerate(self.alphabets):
            btn = tk.Button(self.alph_frame, text=letter.upper(), font=('Arial', 16),
                            width=3, height=1, bg="#DDDDDD", fg="#001f3f",
                            command=lambda l=letter: self.guess_letter(l), state='disabled')
            btn.grid(row=i // 13, column=i % 13, padx=2, pady=2)
            self.buttons[letter] = btn

    def start_game(self):
        self.word = get_new_word()
        self.guessed.clear()
        self.incorrect.clear()
        self.chances = self.max_chances
        self.result_var.set("")
        self.reset_btn.config(state='normal')
        for btn in self.buttons.values():
            btn.config(state='normal', bg="#DDDDDD", fg="#001f3f", text=btn['text'].replace('✓', '').replace('✗', ''), font=('Arial', 16))
        self.clear_canvas()
        self.update_display()

    def reset_game(self):
        self.start_game()

    def update_display(self, initial=False):
        if not initial and not self.word:
            self.word_var.set("_ " * 6)
            self.status_var.set("Press Start to play!")
            return
        display_word = ' '.join([c if c in self.guessed else '_' for c in self.word])
        self.word_var.set(display_word)
        self.status_var.set(f"Guesses left: {self.chances}")
        self.draw_hangman(self.max_chances - self.chances)

    def guess_letter(self, letter):
        if letter in self.guessed or letter in self.incorrect:
            return  # Ignore repeated guesses

        btn = self.buttons[letter]
        if letter in self.word:
            self.guessed.add(letter)
            btn.config(bg="#2ECC40", fg="white", text=f"{letter.upper()}✓")
        else:
            self.incorrect.add(letter)
            self.chances -= 1
            btn.config(bg="#FF4136", fg="#888888", text=f"{letter.upper()}✗")
            btn.config(font=('Arial', 16, 'overstrike'))

        btn.config(state='disabled')

        self.update_display()
        self.check_game_end()

    def check_game_end(self):
        if all(c in self.guessed for c in self.word):
            self.result_var.set("Congratulations! You won!")
            self.disable_alpha_buttons()
        elif self.chances <= 0:
            self.result_var.set(f"Game over! Word was: {self.word}")
            self.disable_alpha_buttons()

    def disable_alpha_buttons(self):
        for btn in self.buttons.values():
            btn.config(state='disabled')

    def clear_canvas(self):
        self.canvas.delete("all")

    def draw_hangman(self, step):
        # Draw parts stepwise: base, pole, beam, rope, head, body, left arm, right arm, left leg, right leg
        self.clear_canvas()
        if step >= 1:  # base
            self.canvas.create_line(30, 270, 220, 270, width=4)
        if step >= 2:  # pole
            self.canvas.create_line(65, 270, 65, 50, width=4)
        if step >= 3:  # beam
            self.canvas.create_line(65, 50, 170, 50, width=4)
        if step >= 4:  # rope
            self.canvas.create_line(170, 50, 170, 80, width=4)
        if step >= 5:  # head
            self.canvas.create_oval(150, 80, 190, 120, width=4)
        if step >= 6:  # body
            self.canvas.create_line(170, 120, 170, 180, width=4)
        if step >= 7:  # left arm
            self.canvas.create_line(170, 130, 140, 160, width=4)
        if step >= 8:  # right arm
            self.canvas.create_line(170, 130, 200, 160, width=4)
        if step >= 9:  # left leg
            self.canvas.create_line(170, 180, 150, 230, width=4)
        if step >= 10:  # right leg
            self.canvas.create_line(170, 180, 190, 230, width=4)

# Launch game
root = tk.Tk()
game = HangmanGame(root)
root.mainloop()
