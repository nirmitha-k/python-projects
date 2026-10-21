import random
words = ['python','java','javascript','ruby','swift']

chosen_word = random.choice(words)
display_word = ['_' for _ in chosen_word]
attempts = 8

while attempts>0 and '_' in display_word:
    print("\n"+' '.join(display_word))
    guess = input("guess a letter:").lower()
    if guess in chosen_word:
        for index,letter in enumerate(chosen_word):
            if letter == guess:
                display_word [index] = guess
    else:
        print("wrong guess!!")
        attempts -=1

if '_' not in display_word:
    print("you guessed the word!")
    print(' '.join(display_word))
    print("you survived")
else:
    print("you ran out of attempts\n the word is" + chosen_word)
    print("you lost")