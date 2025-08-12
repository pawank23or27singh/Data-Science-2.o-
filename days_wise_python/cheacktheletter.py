word_list=["ardvark","baboon","camel"]
import random
chosen_word=random.choice(word_list)
guess=input("Guess a lettee:").lower()

for letter in chosen_word:
    if letter==guess:
        print("Right")
    else:
        print("Wrong")