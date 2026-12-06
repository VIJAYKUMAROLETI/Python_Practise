# Question: Accept two strings from the user and perform the following operations: 
# • Join both strings. 
# • Display both strings with a space between them. 
# • Repeat the first string five times. 
# • Display the combined string in uppercase and lowercase. 
# Concepts to Use: 
# • String concatenation (+) 
# • String repetition (*) 
# • upper() method 
# • lower() method 
# • Variables 
# • User input 

str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

combined = str1 + str2
print("Strings with a space:", str1 + " " + str2)
print("First string repeated five times:", str1 * 5)
print("Combined string in uppercase:", combined.upper())
print("Combined string in lowercase:", combined.lower())