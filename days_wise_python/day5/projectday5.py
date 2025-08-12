#Password generator
import random
letters=["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
symbols=["!","@","#","$","%","^","&","*","(",")","_","+","-","=","<",">","?","/"]
numbers=["1","2","3","4","5","6","7","8","9"]
print("Welcome to the PyPassword Generator!")
nr_letters=int(input("How many letters would you like in your password?\n"))
nr_symbols=int(input("How many symbols would you like?\n"))
nr_numbers=int(input("How many numbers would you like?\n"))
#easy level
# password=""
# #nr_letters=4
# for char in range(1,nr_letters+1):
#     password+=random.choice(letters)
# for char in range(1,nr_symbols+1):
#     password+=random.choice(symbols)
# for char in range(1,nr_numbers+1):
#     password+=random.choice(numbers)
# print(password)
password_list=[]
#nr_letters=4
# import random
#  x = [1,2,3,4,5]
#  random.shuffle(x)
#  x
# [5, 2, 4, 3, 1] it is a use of shuffle function to rendom list of numbers the password
for char in range(1,nr_letters+1):
    password_list+=random.choice(letters)
for char in range(1,nr_symbols+1):
    password_list+=random.choice(symbols)
for char in range(1,nr_numbers+1):
    password_list+=random.choice(numbers)
print(password_list)
random.shuffle(password_list)
print(password_list)
password= ""
for char in password_list:
    password +=char
print(f"Your password is :{password}")
