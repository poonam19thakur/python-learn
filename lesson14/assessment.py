secret = 38
hearts = 5
guess_1 = int(input("What's your first guess ?? "))
while hearts:
    if guess_1 == secret:
        print("YOU WON 👑👑\n","YAY!!")
        break
    elif guess_1 < secret:
        print("THE SECRET NUMBER IS BIGGER THAN YOUR NUMBER!!")
        hearts -= 1
        print("1 HEART GONE 💘\n",f" {hearts} HEARTS LEFT ❤")
        print("TRY AGAIN🔀")
        guess_1 = int(input("What's your guess ?? "))
    elif guess_1 > secret:
        print("THE SECRET NUMBER IS SMALLER THAN YOUR NUMBER!!")
        hearts -= 1
        print("1 HEART GONE 💘\n",f" {hearts} HEARTS LEFT ❤")
        print("TRY AGAIN🔀")
        guess_1 = int(input("What's your guess ?? "))
if hearts == 0:
    print("YOU LOST!!")    