def prime_check(number):
    is_prime=True
    for i in range(2,number):
        if number %i==0:
            is_prime==False
    if is_prime:
        print(f"It is the prime number")
    else:
        print("It is not a prime number")
n= int(input("Enter the your number"))
prime_check(number=n)