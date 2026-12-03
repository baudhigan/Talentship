def factorial(n):
    fact=1

    for i in range(1, n+1):
        fact = fact*i
    
    return fact

number = int(input("Enter the number:"))

if number<=0:
    print("Invalid Number")
else:
    print("Factorial = ", factorial(number))

# def Factorial(n):
#     if n==1:
#         return 1
#     return n*Factorial(n-1)

# number = int(input())
# print(Factorial(number))