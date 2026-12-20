secret = 27
max_attempts = 5
count = 0
guess = 0

print("🎮 NUMBER GUESSING GAME 🎮")
print("I have a secret number between 1 and 50.")
print("You have 5 attempts to guess it.\n","OR\n","You have 5 lives to guess it.💖💖💖💖💖")
print("After each wrong guess I will give you a hint.")
print()

while count < max_attempts and guess != secret:
    guess = int(input("Your guess: "))
    if guess == int:
        continue
    else:
        print("💀💀ERROR 456💀💀")
    count += 1
    if guess == secret:
        print("You guessed it! You win!")
    else:
        if guess > secret:
            diff = guess - secret
        else:
            diff = secret - guess

        if diff >= 20:
            print("Ice cold")
        elif diff >= 10:
            print("Cold")
        elif diff >= 5:
            print("Warm")
        else:
            print("Hot")

        remaining = max_attempts - count
        if remaining > 0:
            print("Lives left: ", end="")
            for life in range(remaining):
                print("❤️", end=" ")
            print()

if guess != secret:
    print("💀Game Over💀")
    print(f"The secret number was {secret}.")
    