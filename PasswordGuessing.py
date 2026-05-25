import random

easy_word = ["apple","train","money","india"]
medium_word = ["pseudoCode","laptop","c++","java"]
hard_word = ["diamond","mountain","Umbrella"]

print("Welcome to the password guessing game")
print("Choosing difficulty level :(easy,medium,hard)")

level = input("Enter a level: ").lower()

if level == "easy":
    secret = random.choice(easy_word)
elif level == "medium":
    secret = random.choice(medium_word)
elif level == "hard":
    secret = random.choice(hard_word)
else:
    print("Invalid choice")
    secret = random.choice(easy_word)

attempts = 0

print("Guess the secret password")
while True:
    guess = input("Enter your guess:").lower()
    attempts = attempts + 1
    if guess == secret:
        print("Congratulations! You Guessed it in" , attempts , "attempts")
        break

    hint = ""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    
    print("Hint :"+hint)

print("Game over")


