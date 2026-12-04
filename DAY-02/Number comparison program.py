# Question: Write a Python program to accept two numbers from the user and compare them. Display 
# whether the first number is greater than, less than or equal to the second number. 
# Concepts to Use: 
# • Variables 
# • User input 
# • Type conversion 
# • Comparison operators (==, !=, >, <, >=, <=) 
# • Boolean values (True, False) 
# • print() function 

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print(num1," is greater than ",num2, " : ", num1 > num2)
print(num1," is less than ",num2, " : ", num1 < num2)
print(num1," is equal to ",num2, " : ", num1 == num2)
print(num1," is not equal to ",num2, " : ", num1 != num2)
print(num1," is greater than or equal to ",num2, " : ", num1 >= num2)
print(num1," is less than or equal to ",num2, " : ", num1 <= num2)