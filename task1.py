# Python class assignment Tuesday, 19.11.2024
# Task 1 

"""TASK 1
Create a variable called age and ask the user to enter their age. 
Use a try-except-else block to make sure the user enters an integer value. 
If they enter a value that is not an integer, display an error message prompting them to enter a valid number. 
If the user enters a valid integer value, display a message thanking them and end the program.

Your result could look like:
what is your age?kl
please enter a number
what is your age?30
30
thank you for entering your age """

while True:
    try:
        age = int(input("what is your age: "))
        
    except ValueError:
        print("Please enter a number")
    else:
        print(age)
        print("thank you for entering your age")
        break

def parse_input(user_input):
    n1, op, n2 = str(user_input).split(" ")
    print(n1, op, n2)
    
parse_input('1 - 1')