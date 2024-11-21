# Python class assignment Tuesday, 19.11.2024
# Task 3 - An interactive calculator
"""In this exercise, your are given code for a program that is a basic calculator. 
User input is assumed to be a mathematical formula that consist of a number, a
n operator (at least + and -), and another number, separated by white space (e.g. 1 + 1). 
Here is the basic code for the calculator:"""

# create a new exception class called "MathematicalError" from BaseException class
class MathematicalError(Exception):
    def __init__(self, message="Something went wrong!"):
        self.message=message
        super().__init__(self.message)

# write a function called parse_input that parses all the user input according to rules list defined in the exercise text
def parse_input(user_input):

    n1, op, n2 = str(user_input).split(" ")
    lst = [n1, op, n2]
    n1 = float(n1)
    n2 = float(n2)
        
    if len(lst) != 3:
        raise MathematicalError
    if ((op != '+') and (op != '-') and (op != '*') and (op != '/')):
        raise MathematicalError
    return n1, op, n2

# function calculate takes 2 integers and an operation type as an argument
def calculate(n1, op, n2):

    if op == '+':
        return n1 + n2
    if op == '-':
        return n1 - n2
    if op == '*':
        return n1 * n2
    if op == '/':
        return n1 / n2

while True:
    try:
        user_input = input('>>> ')
        if user_input == 'quit':
            break
        
        n1, op, n2 = parse_input(user_input)
        
        result = calculate(n1, op, n2)
        print(result)
        
    except MathematicalError:
        print("Error occured")
    except ValueError:
        raise MathematicalError  
    
        