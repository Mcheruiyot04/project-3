import math

number = float(input("Enter a number: "))

if number < 0:
    print("Square root of a negative number is not real.")
else:
    result = math.sqrt(number)
    print("The square root is:", result)
