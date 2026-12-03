import random

secret = random.randint(1, 10)
print("I don think one number from 1 to 10. Try guess am!")

for i in range(3):
    guess = int(input("Enter your guess: "))
    
    if guess == secret:
        print("Correct! You win! 🎉")
        break
    elif guess < secret:
        print("Too low! Try higher")
    else:
        print("Too high! Try lower")
else:
    print(f"Game over! The number na {secret}")
