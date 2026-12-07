import random
animals=["dog","tiger","cat","lion","bee"]
word=random.choice(animals)
hidden_word = "_" * len(word)
print(hidden_word)
guessed_letters = []
incorrect_guesses = 0
wrong_letters = []
while "_" in hidden_word and incorrect_guesses < 6:
    guess = input("Enter a letter: ").lower().strip()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue
    if guess in wrong_letters:
        print("You already tried that letter!")
        continue

    if guess in word:
        print("Correct guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        wrong_letters.append(guess)
        incorrect_guesses += 1

    hidden_word = ""

    for letter in word:
        if letter in guessed_letters:
            hidden_word += letter
        else:
            hidden_word += "_"

    print(hidden_word)
    print("Incorrect guesses:", incorrect_guesses)
    print("Wrong letters:", wrong_letters)
if "_" not in hidden_word:
    print("Congratulations! You guessed the word:", word)
else:
    print("Game over! The word was:", word)