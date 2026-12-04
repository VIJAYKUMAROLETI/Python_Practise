# Question: Write a Python program to accept two numbers from the user and perform addition, 
# subtraction, multiplication, division, floor division, modulus and exponentiation. Display all the results. 
# Concepts to Use: 
# • Variables 
# • input() function 
# • Type conversion using int() or float() 
# • Arithmetic operators (+, -, *, /, //, %, **) 
# • print() function 

num1 = int(input())
num2 = int(input())

# Perform arithmetic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
floor_division = num1 // num2
modulus = num1 % num2
exponentiation = num1 ** num2

# Display the results
print("Addition = ", addition)
print("Subtraction = ", subtraction)
print("Multiplication = ", multiplication)
print("Division = ", division)
print("Floor Division = ", floor_division)
print("Modulus = ", modulus)
print("Exponentiation = ", exponentiation)