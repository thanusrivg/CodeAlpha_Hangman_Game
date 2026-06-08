import random

def play_hangman():
    # 1. Our list of 5 predefined words
    word_list = ["python", "alpha", "intern", "coding", "project"]
    
    # Pick a random word from the list
    secret_word = random.choice(word_list)
    
    # Store letters the user guesses
    guessed_letters = []
    
    # Track lives (max 6 wrong guesses)
    incorrect_guesses_left = 6

    print("Welcome to CodeAlpha Hangman!")
    print("Can you guess the secret word?")
    print("--------------------------------")

    # This loop runs continuously until the game ends
    while incorrect_guesses_left > 0:
        
        # Create the hidden word look (e.g., p _ t h _ n)
        displayed_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word += letter + " "
            else:
                displayed_word += "_ "
        
        print(f"\nWord: {displayed_word.strip()}")
        print(f"Attempts remaining: {incorrect_guesses_left}")
        print(f"Guesses so far: {', '.join(guessed_letters) if guessed_letters else 'None'}")

        # Check if the player won (no underscores left)
        if "_" not in displayed_word:
            print(f"\n🎉 Congratulations! You guessed the word: {secret_word.upper()}!")
            break

        # Ask the player for a letter
        guess = input("Guess a letter: ").lower().strip()

        # Validation: Make sure they typed exactly one letter
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid input. Please enter a single letter.")
            continue
        
        # Validation: Make sure they haven't guessed it already
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a different letter.")
            continue

        # Record the guess
        guessed_letters.append(guess)

        # Check if the guess is right or wrong
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            print(f"❌ Sorry, '{guess}' is not in the word.")
            incorrect_guesses_left -= 1

    # If they run out of lives
    if incorrect_guesses_left == 0:
        print("\n--------------------------------")
        print(f"💀 Game Over! You ran out of attempts.")
        print(f"The secret word was: {secret_word.upper()}")

if __name__ == "__main__":
    play_hangman()
