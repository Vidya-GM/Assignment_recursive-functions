# Python class assignment Tuesday, 19.11.2024
# Task 2
"""Write a program that uses a try-except block to check if a list contains an element. 
If the element exists in the list, the program should print the index of the element. 
If the element does not exist in the list, the program should print an error message.

initial list:

list = ["apple", "banana", "cherry", "dates"]
Your result could look like:
Enter the element you want to find: pineapple
The element does not exist in the list.
Enter the element you want to find: dates
The index of the element is:  3"""

list = ["apple", "banana", "cherry", "dates"]
while True:
    try:
        element = input("enter the element you want to find: ")
        index = list.index(element)
        print(f"the index of the element is {index}")
        break
    except ValueError:
        print("Emement does not exits in the list")