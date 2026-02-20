import random

print("🎮 Welcome to Hangman Game!")

# Step 1: Word list
words = ["python", "apple", "intern", "laptop", "code"]

# Step 2: Random word choose
word = random.choice(words)

guessed_letters = []
attempts = 6

print("Guess the word letter by letter!")

while attempts > 0:

    # Display the word
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check win condition
    if all(letter in guessed_letters for letter in word):
        print("🎉 Congratulations! You guessed the word correctly!")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        attempts -= 1
        print("❌ Wrong guess!")
        print("Remaining attempts:", attempts)
    else:
        print("✅ Correct guess!")

if attempts == 0:
    print("\n💀 Game Over!")
    print("The correct word was:", word)