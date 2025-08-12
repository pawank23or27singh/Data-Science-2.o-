names_string = input("Give me everybody's names, separated by a comma. ")
names=names_string.split(", ")
import random

# Getthe totalnumber of items in list.
num_items = len(names)

# Generate random numbers between 0 and the last index.
random_choice = random.randint(0, num_items - 1)
person_who_will_play= names[random_choice]#random.choice(names)

print(person_who_will_play + " is going to buy the meal today!")#print(f"{person_who_will_play} is going to buy the meal today!")