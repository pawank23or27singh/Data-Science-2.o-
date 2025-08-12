import random
world_list=["ardvak","baboon","camel"]
chosen_word=random.choice(world_list)
print(f'passt,the solution is {chosen_word}')
guess=input("Guess a latter:").lower()
for latter in chosen_word:
    if latter==guess:
        print("Right")
    else:
        print("Wrong")       