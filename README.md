[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/IMX1Khgy)
# Python Basics - Exceptions 1

## [OPTIONAL] Reading Documentation (45 mins)

Please read the Python 3 documentation on exceptions, which can be found on:

https://docs.python.org/3/tutorial/errors.html


# Python basics - Exceptions-II

## IIa: Theoretical Warm Up

Write short answers (2-5 sentences) to the following questions:

1. Name three things that exception processing is good for.
2. What happens to an exception if you don’t do anything special to handle it?
3. How can your script recover (program continuation) from an exception?
4. What is the ```try``` statement for?
5. What are the two common variations of the ```try``` statement?
6. What is the ```raise``` statement for?

## IIb: Practical Warm Up

1. Place ```result="You can't divide by 0"``` in the correct place below such that the program avoids a ```ZeroDivisionError```.

```python
#Type your answer below (pick the correct line).

a=5
b=0
try:
    result=a/b
except ZeroDivisionError:


print(result)
```

2. Place ```msg="You can't add int to string"``` in the correct place below such that the program avoids a ```BaseExceptionError```.

You can use ```except Exception```, although normally you should be careful using such powerful exception statements.

```python
#Type your answer below.

a="Hello World!"
try:
    a + 10



print(msg)

```
3. Place ```msg="You're out of list range"``` in the correct place below such that the program avoids an ```IndexError```.

```python
#Type your answer below.

lst=[5, 10, 20]

try:
    print(lst[5])


print(msg)
```


# Error handling exercises 


## TASK 1
Create a variable called `age` and ask the user to enter their age. Use a `try-except-else` block to make sure the user enters an integer value. If they enter a value that is not an integer, display an error message prompting them to enter a valid number.  If the user enters a valid integer value, display a message thanking them and end the program.

- Your result could look like:

```
what is your age?kl
please enter a number
what is your age?30
30
thank you for entering your age 
```

## TASK 2
Write a program that uses a `try-except` block to check if a list contains an element. If the element exists in the list, the program should print the index of the element. If the element does not exist in the list, the program should print an error message.

initial list:

```
list = ["apple", "banana", "cherry", "dates"]
```

- Your result could look like:

```
Enter the element you want to find: pineapple
The element does not exist in the list.
Enter the element you want to find: dates
The index of the element is:  3
```
## TASK 3-An interactive calculator

In this exercise, your are given code for a program that is a basic calculator. User input is assumed to be a mathematical formula that consist of a number, an operator (at least + and -), and another number, **separated by white space** (e.g. 1 + 1). Here is the basic code for the calculator:

```python
# create a new exception class called "MathematicalError" from BaseException class
class MathematicalError(Exception):pass

# write a function called parse_input that parses all the user input according to rules list defined in the exercise text
def parse_input(user_input):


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
  user_input = input('>>> ')
  if user_input == 'quit':
    break
  result = calculate(n1, op, n2)
  print(result)
```

An interaction could look like this (easiest if you run this on Idle):

```python
>>> 1 + 1
2.0
>>> 3.2 - 1.5
1.7000000000000002
>>> quit
```

Your task is to right a function called `parse_input`,that splits user input using `str.split()`, and checks (using exceptions) whether the following list of things are valid (using try and except):

1. If the input does not consist of 3 elements, raise a `MathematicalError`, which is a **custom Exception**. **_(Hint: create a custom exception class)_**
2. Try to convert the first and third input to a float type(like so: float_value = float(str_value)). Catch any `ValueError`(built-in exception) that occurs, and instead raise a `MathematicalError` (custom exception).
3. If the second input is not '+' or '-' (or any other operator that you use), again raise a `MathematicalError`.

If the input is valid, perform the calculation and print out the result (as in the code above). The user is then prompted to provide new input, and so on, until the user types "quit".






