#Wordle Game
#Carolyn Wilkinson
#Ingrid Aldum
#20152971
#Certificate IV in IT (Web Development)

#Add Import statements

import random

# Variables and Constants

DEBUG = False



# Application Functions

#Choose target word function

def random_target_word(words):
    target_word = random.choice(words)
    return target_word



# Read File Into Word List function
def read_words_into_list(filename):
    """ Reads words in a file into an empty list, then returns the list of words

    Arguments
    ---------
    filename takes an input of a .txt file
    Returns:
    -------
    words_list - a list of strings
    Examples
    --------
    >>> read_words_into_list("target_words.txt")
    ['apple', 'train', 'world']
    """
    
    file = open(filename, "r")
    words_list = file.read().split()
    file.close()
    return words_list
    



# Display score function

def display_score(guess_word, score):
    score_output = []

    for number in score:
        if number == 0:
            score_output.append("-")
        elif number == 1:
            score_output.append("?")
        elif number == 2:
            score_output.append("X")

    score_line = ""
    for symbol in score_output:
        score_line += symbol + " "

    word_line = ""
    for letter in guess_word.upper():
        word_line += letter + " "

    print(score_line.strip())
    print(word_line.strip())
            

# Score Guess Function
def score_guess(guess_word, target_word):
    """Validates user input and checks against target word

    Arguments
    ---------
    guess_word(string) takes an input from user to compare to target_word
    target_word(string) is inputted by the user to be compared with
    Returns:
    -------
    score (tuple): list of numbers showing comparison between guess and target

    Examples
    --------
    >>> print(score_guess(hello))
    H E L L O
    2 2 2 2 2

    >>> guess_word = apple
    >>> target_word = ample
    Score: [2, 0, 2, 2, 2]
    """
    
    guess_word = guess_word.strip().lower()
    target_word = target_word.strip().lower()

        
    
    score = [0]*len(target_word)
       
    for letter in range(len(target_word)):
        if guess_word[letter] == target_word[letter]:
            score[letter] = 2
            
    for letter in range(len(target_word)):
        if score[letter] == 0 and guess_word[letter] in target_word:
            score[letter] = 1
             
    return score
    


# Display Greeting Function
def show_greeting():
    while True:
        name = input("Hello, what is your name? ")
        if name == "":
            print("Please enter a valid name.")
        else:
            break
    print(f"Welcome to my Wordle game, {name}!")
    return name

# Display Instructions Function
def show_instructions():
    print("How to play:")
    print("Please type your 5 letter guess when prompted")
    print("If your word is correct, you will see X X X X X in the result")
    print("If some letters are correct but in the wrong spot you will see ?")
    print("If letters are wrong, you will see a -")
    print("Type 'help' at any time to review instructions.")
    print("You have 6 guesses to get the word right!")
    
# Write results to file function
def write_results(name, guesses_used, successful, target_word):
    record = open("gameresults.txt", "a")
    record.write(f"{name}, {guesses_used}, {successful}, {target_word}\n")
    record.close()


#Play Game Function
def play_game():
    name = show_greeting()
    want_instructions = input("Would you like instructions? Y/N ").strip().upper()
    if want_instructions == "Y":
        show_instructions()
    while True:
        words_list = read_words_into_list("target_words.txt")
        target_word = random_target_word(words_list)
        valid_words = read_words_into_list("all_words.txt")
        guess_count = 0
        guess_left = 6
        successful = False
        while guess_count < 6:
            guess_word = input("What is your guess? ").lower()
            if guess_word == "help":
                show_instructions()
                continue
            if len(guess_word) != len(target_word):
                print("Error: Words must be the same length.")
                continue
            
            elif guess_word not in valid_words:
                print("Error: Please enter a valid word.")
                continue


            score = score_guess(guess_word,target_word)
            display_score(guess_word, score)

            if score == [2, 2, 2, 2, 2]:
                print("Congratulations! You guessed the word!")
                successful = True
                break

            guess_count += 1
            guess_left -=1
            print(f"You have {guess_left} guesses remaining.")

        if guess_count == 6 and score != [2, 2, 2, 2, 2]:
            print(f"Sorry, you ran out of guesses. The word was '{target_word.upper()}'.")

        if successful:
            guesses_used = guess_count + 1
        else:
            guesses_used = guess_count

        write_results(name, guesses_used, successful, target_word)

        while True:
            play_again = input("Would you like to play again? Y/N ").strip().upper()
            if play_again == "Y":
                break
            elif play_again == "N":
                print("Thanks for playing!")
                return
            else:
                print("Invalid input. Enter Y or N.")

      

                

def test_game():    
    # Test Case 1
    ## Arrange
    guess_word = "hello"
    target_word = "train"

    ## Act
    score_test = score_guess(guess_word, target_word)

    ## Assert
    print("Score:", score_test, "Expected:", [0, 0, 0, 0, 0])

    # Test Case 2
    ## Arrange
    guess_word = "hello"
    target_word = "hello"

    ## Act
    score = score_guess(guess_word, target_word)

    ## Assert
    print("Score:", score, "Expected:", [2, 2, 2, 2, 2])

    # Test Case 3
    # set guess word to "world"
    guess_word = "world"
    # TODO: set target word to "hello"
    target_word = "hello"
    # TODO: set score to score guess (guess word and target word)
    score = score_guess(guess_word, target_word)
    # TODO: display the score
    print("Score: ", score)

    # Test Case 4
    ## Arrange
    all_word_filename = "all_words.txt"

    ## Act
    all_word_list = read_words_into_list(all_word_filename)

    ## Assert
    print("Got:", all_word_list[:5], "Expected:", ['aahed', 'aalii', 'aargh', 'aarti', 'abaca'])

    # Test Case 5

    ## Arrange
    target_word_filename = "target_words.txt"

    ## Act
    target_word_list = read_words_into_list(target_word_filename)

    ## Assert
    #TODO: Create the statement to show the last 5 words and check that they are correct
    def five_words(words):
        print(words[-5:])

    five_words(target_word_list)

  


#TODO: Main Program
if DEBUG:
    test_game()
else:
    play_game()






