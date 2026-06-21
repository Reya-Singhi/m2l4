lower =int(input("Enter the lower number:"))
upper =int(input("Enter the upper number:"))
print(" The prime numbers between", lower, "and", upper, "are:")
for number in range(lower,upper +1):
    if number > 1:
        for i in range(2,number):
            if (number % i) == 0:
                break
        else:
            print(number)