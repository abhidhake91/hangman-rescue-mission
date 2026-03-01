import random

# List of possible words
word_list = ["magic", "dragon", "castle", "wizard", "sword"]

# Choose random word
secret_word = random.choice(word_list)

# Create display with underscores
display = ["_"] * len(secret_word)

# Limit incorrect guesses
max_attempts = 6
wrong_guesses = 0

print("🏰 Welcome to the Magical Hangman Game!")
print("Guess the secret word to save the prisoner!")
print(" ".join(display))

# Game loop
while wrong_guesses < max_attempts and "_" in display:
    
    guess = input("Guess a letter: ").lower()

    if guess in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
        print("Correct guess! ✨")
    else:
        wrong_guesses += 1
        print("Wrong guess! ❌")
        print("Attempts left:", max_attempts - wrong_guesses)

    print(" ".join(display))

# Win or lose
if "_" not in display:
    print("🎉 You saved the prisoner!")
else:
    print("💀 Game Over! The word was:", secret_word)