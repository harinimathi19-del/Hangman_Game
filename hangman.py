import random

words = ["apple", "tiger", "house", "python", "flower"]

word = random.choice(words)

guessed_letters = []

attempts = 6
print("================================")
print("       HANGMAN GAME")
print("================================")

print("Guess the hidden word!")
print("You have 6 attempts.")
while attempts > 0:
    print("\nWord:", end=" ")

    for letter in word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")

    print("\nAttempts left:", attempts)
    guess = input("\nGuess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue
    
    if guess in word:
        print("Correct guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        attempts -= 1
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You Win!")
        break
    if attempts == 0:
     print("\nGame Over!")
    print("The correct word was:", word)