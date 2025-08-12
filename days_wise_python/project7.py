import random
world_list=["ardvak","baboon","camel"]
chosen_word=random.choice(world_list)
print(f'pssst,the solution is {chosen_word}.')
display=[]
word_length=len(chosen_word)
for _ in range(word_length):
    display+="_"
print(display)

guess=input("Guess a letter:").lower()
for position in  range (word_length):
    letter=chosen_word[position]
    if letter==guess:
     display[position]= letter
print(display)