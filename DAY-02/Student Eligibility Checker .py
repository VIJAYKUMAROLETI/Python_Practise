#  Student Eligibility Checker 
# Question: Write a Python program to check whether a student is eligible for a scholarship. 
# Conditions: 
# • Student age must be between 18 and 25. 
# • Student percentage must be greater than or equal to 85. 
# • Family annual income must be less than ₹3,00,000. 
# Display whether the student is eligible or not. 
# Concepts to Use: 
# • Variables 
# • User input 
# • Type conversion 
# • Comparison operators 
# • Logical operators (and, or, not) 
# • Boolean expressions 
# • print() function 

age = int(input("Enter your age: "))
percentage = float(input("Enter your percentage: "))        
income = float(input("Enter your family's annual income: "))

if 18 <= age <= 25 and percentage >= 85 and income < 300000:
    print("You are eligible for the scholarship.")
else:
    print("You are not eligible for the scholarship.")