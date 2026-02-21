import random

# Simple word list
word_list = ["apple", "house", "bread", "light", "happy", "table", "water", "music", "plant", "world"]

# Pick a random word
secret_word = random.choice(word_list)
word_length = len(secret_word)
max_attempts = 6

print("Welcome to Wordle!")
print(f"Guess the {word_length}-letter word. You have {max_attempts} attempts.\n")

attempts = 0
while attempts < max_attempts:
    guess = input(f"Attempt {attempts + 1}: ").lower()
    
    if len(guess) != word_length:
        print(f"Please enter a {word_length}-letter word.\n")
        continue

    feedback = ""
    for i in range(word_length):
        if guess[i] == secret_word[i]:
            feedback += "C"  # Correct letter, correct place
        elif guess[i] in secret_word:
            feedback += "W"  # Correct letter, wrong place
        else:
            feedback += "X"  # Letter not in word

    print(feedback + "\n")
    
    if guess == secret_word:
        print(f"Congrats! You guessed the word '{secret_word}' in {attempts + 1} attempts!")
        break
    
    attempts += 1

if guess != secret_word:
    print(f"Sorry! You ran out of attempts. The word was '{secret_word}'.")