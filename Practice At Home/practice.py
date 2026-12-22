import random
import tkinter as tk

secret_number = random.randint(1, 20)
attempts = 0

def check_guess(guess):
  """Checks the user's guess and returns a message."""
  global attempts
  attempts += 1

  if guess < secret_number:
    return f"Too low! Try higher. (Attempts: {attempts})"
  elif guess > secret_number:
    return f"Too high! Try lower. (Attempts: {attempts})"
  else:
    return f"You got it in {attempts} tries! 🎉"


def handle_guess_click():
  """Runs when the 'Guess' button is clicked."""
  user_text = entry.get()

  if user_text.isdigit():
    guess = int(user_text)
    message = check_guess(guess)
    result_label.config(text=message)
    entry.delete(0, tk.END)
  else:
    result_label.config(text="Please enter a valid number!")


def reset_game():              
  """Starts a new round."""           
  global secret_number, attempts
  secret_number = random.randint(1, 20)            
  attempts = 0                   
  result_label.config(text="New game started! Guess 1 to 20.")                
  entry.delete(0, tk.END)                 

window = tk.Tk()                        
window.title("Number Guessing Game")                
window.geometry("320x250")                       

tk.Label(window, text="Guess a number (1 - 20):", font=("Arial", 12, "bold")).pack(pady=10)

entry = tk.Entry(window, font=("Arial", 12), justify="center")
entry.pack(pady=5)

tk.Button(window,text="Guess",command=handle_guess_click,bg="#4CAF50",fg="white",width=12,).pack(pady=8)

result_label = tk.Label(window, text="Type a number and click Guess!", font=("Arial", 10))
result_label.pack(pady=10)

tk.Button(window, text="Play Again", command=reset_game, width=12).pack(pady=5)

window.mainloop()