import tkinter as tk
from tkinter import ttk, messagebox
import random

class GuessingGameGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Guessing Quest🎮")
        self.root.geometry("600x700")
        self.root.configure(bg="#1a1a2e")
        
        # Game variables
        self.secret_number = random.randint(0, 100)
        self.attempts = 0
        self.game_over = False
        
        # Configure styles
        self.setup_styles()
        
        # Create UI elements
        self.create_widgets()
        
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Custom styling
        style.configure('Title.TLabel', font=('Arial', 28, 'bold'), background='#1a1a2e', foreground='#00d4ff')
        style.configure('Subtitle.TLabel', font=('Arial', 12), background='#1a1a2e', foreground='#aaaaaa')
        style.configure('Message.TLabel', font=('Arial', 11), background='#16213e', foreground='#ffffff', wraplength=500)
        style.configure('Attempts.TLabel', font=('Arial', 14, 'bold'), background='#1a1a2e', foreground='#ffd700')
        style.configure('Success.TLabel', font=('Arial', 18, 'bold'), background='#1a1a2e', foreground='#00ff00')
        style.configure('Error.TLabel', font=('Arial', 12), background='#1a1a2e', foreground='#ff6b6b')
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, style='TFrame')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = ttk.Label(main_frame, text="🎮 GUESSING QUEST 🎮", style='Title.TLabel')
        title_label.pack(pady=(0, 10))
        
        subtitle_label = ttk.Label(main_frame, text="I'm thinking of a number between 0 and 100...", style='Subtitle.TLabel')
        subtitle_label.pack(pady=(0, 20))
        
        # Message display area
        self.message_frame = tk.Frame(main_frame, bg='#16213e', relief=tk.SUNKEN, bd=2)
        self.message_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        self.message_text = tk.Text(self.message_frame, height=8, width=60, bg='#16213e', fg='#ffffff',
                                     font=('Arial', 11), relief=tk.FLAT, state=tk.DISABLED, wrap=tk.WORD)
        self.message_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Attempts counter
        attempts_frame = ttk.Frame(main_frame)
        attempts_frame.pack(fill=tk.X, pady=(0, 15))
        self.attempts_label = ttk.Label(attempts_frame, text="Attempts: 0", style='Attempts.TLabel')
        self.attempts_label.pack()
        
        # Input frame
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        input_label = ttk.Label(input_frame, text="Your guess:", font=('Arial', 11), background='#1a1a2e', foreground='#ffffff')
        input_label.pack(side=tk.LEFT, padx=(0, 10))
        
        self.input_field = ttk.Entry(input_frame, font=('Arial', 12), width=15)
        self.input_field.pack(side=tk.LEFT, padx=(0, 10))
        self.input_field.bind('<Return>', lambda e: self.submit_guess())
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Submit button
        submit_btn = tk.Button(button_frame, text="Submit Guess", command=self.submit_guess,
                               bg='#00d4ff', fg='#000000', font=('Arial', 11, 'bold'),
                               relief=tk.RAISED, bd=2, padx=15, pady=8, cursor='hand2')
        submit_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # New Game button
        new_game_btn = tk.Button(button_frame, text="New Game", command=self.new_game,
                                bg='#ffd700', fg='#000000', font=('Arial', 11, 'bold'),
                                relief=tk.RAISED, bd=2, padx=15, pady=8, cursor='hand2')
        new_game_btn.pack(side=tk.LEFT)
        
        # Display welcome message
        self.display_message("Welcome, Adventurer! 🌟\n\nYour challenge is to guess the hidden number between 0 and 100.\n\nI'll give you hints to help guide you. Good luck! 🍀")
        
    def display_message(self, message):
        self.message_text.config(state=tk.NORMAL)
        self.message_text.insert(tk.END, message + "\n\n")
        self.message_text.see(tk.END)
        self.message_text.config(state=tk.DISABLED)
        
    def submit_guess(self):
        if self.game_over:
            messagebox.showinfo("Game Over", "Please start a new game!")
            return
        
        try:
            guess = int(self.input_field.get())
            self.input_field.delete(0, tk.END)
            
            if guess < 0 or guess > 100:
                self.display_message("❌ Please enter a number between 0 and 100.")
                return
            
            self.attempts += 1
            self.attempts_label.config(text=f"Attempts: {self.attempts}")
            
            if guess == self.secret_number:
                self.display_message(f"🎉 INCREDIBLE! You found the secret number [{self.secret_number}] in {self.attempts} attempt{'s' if self.attempts != 1 else ''}!")
                self.game_over = True
                self.input_field.config(state=tk.DISABLED)
                return
            
            distance = abs(self.secret_number - guess)
            if distance <= 2:
                hint = "🔥 SCORCHING HOT! You're almost there!"
            elif distance <= 5:
                hint = "🌡️ Very warm! Keep going!"
            elif distance <= 15:
                hint = "😊 Warm. You're getting closer."
            else:
                hint = "❄️ Cold. Try a very different number."
            
            direction = "higher ⬆️" if guess < self.secret_number else "lower ⬇️"
            self.display_message(f"Your guess: {guess}\n{hint}\nTry {direction}.")
            
        except ValueError:
            self.display_message("❌ That's not a valid number! Please try again.")
    
    def new_game(self):
        self.secret_number = random.randint(0, 100)
        self.attempts = 0
        self.game_over = False
        self.attempts_label.config(text="Attempts: 0")
        self.input_field.config(state=tk.NORMAL)
        self.input_field.delete(0, tk.END)
        self.message_text.config(state=tk.NORMAL)
        self.message_text.delete(1.0, tk.END)
        self.message_text.config(state=tk.DISABLED)
        self.display_message("Welcome, Adventurer! 🌟\n\nYour challenge is to guess the hidden number between 0 and 100.\n\nI'll give you hints to help guide you. Good luck! 🍀")
        self.input_field.focus()


if __name__ == "__main__":
    root = tk.Tk()
    app = GuessingGameGUI(root)
    root.mainloop()