#main.py

#Get two numbers
first = input("Enter the first number: ")
second = input("Enter the second number: ")

#Convert to integers
num1 = int(first)
num2 = int(second)

#calculate the sum
result = num1 + num2
result2 = num1 - num2
result3 = num1 * num2

#Print the result
print(f"{num1} + {num2} = {result}")
print(f"{num1} - {num2} = {result2}")
print(f"{num1} x {num2} = {result3}")
