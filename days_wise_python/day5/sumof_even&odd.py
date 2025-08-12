target= int(input ("Number between 0 to....:"))
even_sum= 0
for number in range(2,target +1,2):
    even_sum+= number 
print(f"Total number of even sum={even_sum}")
odd_sum=0
for number in range(1,target,2):
    odd_sum+= number
print(f"Total number of odd sum={odd_sum}")

