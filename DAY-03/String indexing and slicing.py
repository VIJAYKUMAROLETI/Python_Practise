# Question: Write a Python program to accept a word from the user and perform the following 
# operations: 
# • Display the first character. 
# • Display the last character. 
# • Display the first three characters. 
# • Display the last three characters. 
# • Display the string in reverse order. 
# Concepts to Use: 
# • String indexing 
# • Positive indexing 
# • Negative indexing 
# • String slicing 
# • Step value in slicing 
# • String length using len() 

word = input("Enter a word: ")
print("First character:", word[0])
print("Last character:", word[-1])
print("First three characters:", word[:3])
print("Last three characters:", word[-3:])
print("String in reverse order:", word[::-1])