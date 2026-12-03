#Write a Python program to calculate the total marks and average marks of a student in five  subjects. Display the student name, individual subject marks, total marks and average marks. 
#Concepts to Use: 
#Variables 
# Integer and float data types 
# input() function 
# Type conversion using int() and float() 
# Arithmetic operators 
# print() function 
name = input("Enter your name : ")
sub1 = int(input())
sub2 = int(input())
sub3 = int(input())
sub4 = int(input())
sub5 = int(input())
total_marks = sub1+sub2+sub3+sub4+sub5
print("Total marks obtained = ", total_marks)
average_marks = total_marks / 5
print("Average_Marks = ",average_marks)
print(int(average_marks))