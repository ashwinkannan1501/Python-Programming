"""
Functions : 
------------
A function in python is a named, resuable block of code designed to perform a specific tasks.
The functions makes the complex programs into manageable pieces and make code easier to test and maintain

Categories of Functions : 
----------------------------
In python , functions fall into 3 primary categories
I. Built-In Functions
II. User Defined Functions
III. Imported Functions (from modules and libraries)

I. Built-In Functions : 
------------------------
Built-in Functions are pre-packaged with python interpreter inside the builtns namespace
They are always available in every Python program without requiring any import statement.

SYNTAX : 
---------
function_name(argument1, argument2, ...)
"""


"""
2. User-Defined Functions : 
----------------------------
User-defined functions are the custom functions written by the user/programmer using the def keyword to write your own function logic for re-usable purpose 

SYNTAX : 
def function_name(parameter1, parameter2):
    # Function body (indented)
    # Optional Return statement

Key Components : 
-----------------
(a) def : keyword that starts the function header
(b) function_name : Custom Function Name , which is later used to call 
(c) Arguments: Actual values passed into the function when you call it.
(d) Docstring (Optional): Triple-quoted string on the first line of the body used for documentation (accessible via help(function_name)).
(d) return (optional) : Exits the function and sends a value back to the caller. If omitted, the function implicitly returns None.

Returning Multiple Values : 
----------------------------
Python functions can return multiple values separated by commas, which python packs into a tuple (because it is immutable ,i.e not changeable after creation)
"""

# Examples for built-in functions : 
number_list = [23, 67, 89, 45, 34]
print("Count:", len(number_list))          
print("Highest:", max(number_list))        
print("Lowest:", min(number_list))         
print("Total:", sum(number_list))          
print("Sorted:", sorted(number_list))      
print("Average:", round(sum(number_list) / len(number_list), 1))  
print("Type:", type(number_list))          # Type: <class 'list'>

def multiple_returns(first_number=0, second_number=0):
    return f'{min(first_number, second_number), max(first_number, second_number)}'
returns = multiple_returns(second_number=78, first_number=56)
print(f'Multiple Returns Functions Value : {returns}')


"""
Scope of Variable : 
---------------------
The Variable Scope determines how long the variable will be active in memory during the execution of the program. 
It is of 2 Types : 1. Local Scope Variable , 2. Global Scope variable
1. Local Scope Variable : Any Variable created inside function executes only while that function executes
2. Global Scope Variable : Variables that are created outside of the user-defined function (main function/propgram) are accessible across the file

Note : To modify the global variable inside the function, declare it with a 'gloabal' keyword

SYNTAX : 
def <function_name>:
    global <variable_name> # explicity declares a global variable that are created inside a function
"""

print("-------------- Addition Program ------------------")
number_1 = float(input("Enter the 1st number : ")) # Global Scope Variable
number_2 = float(input("Enter the 2nd number : "))

# Function with argument/parameter and with return type
# Keyword Arguments : Matched Explicitly by parameter name, allowing arguments to be passed in any order 
def addition(first_number, second_number):
    addition_result = first_number + second_number # Local Scope variable
    return f'{first_number} + {second_number} = {addition_result}'

print(addition(second_number=number_2, first_number=number_1))

print("--------------- Subtraction program ----------------------")
# Function with argument / parameter and without return type
def subtraction(first_number, second_number):
    subtraction_result = first_number - second_number
    print(f'{first_number} - {second_number} = {subtraction_result}')

subtraction(second_number=number_2, first_number=number_1)


print("------------- Multiplication Program -----------------------")
# Function without argument / parameter and with return type
def multiplication():
    number_1 = float(input("Enter the first number : "))
    number_2 = float(input("Enter the second number : "))
    multiplication_result = number_1 * number_2
    return f'{number_1} x {number_2} = {multiplication_result}'

print(multiplication())

print("------------ Division Program ---------------------")
# Function without argument / parameter and without return type 
def division():
    number_1 = float(input("Enter the first number : "))
    number_2 = float(input("Enter the secons number : "))
    try:
        division_result = number_1 / number_2
    except ZeroDivisionError:
        print(f"{number_2} can't be 0 in division")
    else:
        print(f'{number_1} / {number_2} = {division_result}')
    finally:
        print(f'Division program executes successfully without program interruption')

division()


# Positional arguments : Matched strictly by their order in function call
def staff(name, age, role, years_of_experience):
    return f"""
Name : {name}, 
Age : {age}, 
Role : {role},
Years of Experience : {years_of_experience}
"""

print(f"Staff Details : {staff("Ashwin Kannan", 25, "DevOps Engineer", 3)}")


# Default Arguments : Parameter assigns a fallback value if the caller omits them. 
# Default parameters must always comes after non-default parameters
def artithmetic_calculation(num1=0, num2=0):
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2
    try:
        division = num1 / num2
    except ZeroDivisionError:
        print(f"Can't divided by 0")
    else:
        return f"""
Addition : {addition}
Subtraction : {subtraction}
Multiplication : {multiplication}
Division : {division}
            """
first_number = int(input("Enter 1st number : ")) 
second_number = int(input("Enter 2nd number : "))
print(artithmetic_calculation(num2=second_number, num1=first_number)) # Overwrites the default value sets in the function parameter

# Arbitary positional arguments (*args)
# Collects any no of extra positional arguments into a tuple
def student_details(*student):
    print(student)
student_details("Ashwin Kannan", 25, "CSE", "BE", "Panimalar Engineering College")

# Arbitary Keyword Arguments (**kwargs)
# Collects any number of extra keyword arguments into a dictionary
def profile_build(**information):
    print(f'Information : {information}')
    print(f'Type : {type(information)}')
profile_build(name="Ashwin Kannan", state="TamilNadu", city="Chennai", motherTongue="Tamil", age=25)

"""
Anynomous Lambda Function : 
----------------------------
A lambda function is a single expression, unnamed user-defined function created with the 'lambda' keyword.
It is commonly used as short callback inside function
"""
cube = lambda x: x **2
print(f'Cube of 56 is : {cube(56)}')

"""
3) Importing Functions (Modules & Libraries) : 
-----------------------------------------------
Python ships with massive standard library (such as math, random, datetime, os) and supports third-party packages (such as numpy, pandas, matplotlib, requests , opencv, etc,.) as well your own .py files
To use functions defined outside your current python file , use must import them 
"""

# Method 1 : Import the Entire module
# Accessing functions using dot notation(.) (SYNTAX: module.function())
# This keeps namespace clean and avoids name collisions
import math
print(f'Ceil of 56.89 : {math.ceil(56.89)}') # 56
print(f'Square Root of 56.45 : {math.sqrt(56.45)}')

# Method 2 : Import Specific functions directly
# Brings only the selected functions into your current file , so you can call them directly without a dot notation (using a module name (prefix))
from math import floor
print(f'Floor of 34.789 : {floor(34.789)}') # Simple , but sometimes confusion occurs whether this is imported or Built-in Function

# Method 3 : Import with an alias (as)
# Renames a module or function locally to shorten long names or resolve naming conflict

import datetime as dt # shortening the module name
print(f'Current Date : {dt.date.today()}') # Current Date as output

from math import lcm as longest_common_multiple # Enlargening the name to avoid naming conflict
print(f'LCM of (56, 78, 57, 34) : {longest_common_multiple(56, 78, 57, 34)}')

# Method 4 : Wildcard Import (Not Recommended)
# Imports every public functions and variable from a module directly into your namespace / file
# SYNTAX : from module import *
from random import * # * means all (everything)
print(f"Choice of Random : {choice(number_list)}")

"""
Importing your own user defined function :
-------------------------------------------
Any .py file can be imported as a module into another python file using the import statement.
If you save the function in 1 file, you can import and resuse it in another file in the same directory or in a different directory (by adding the path to sys.path list)
"""
import importlib
custom_import = importlib.import_module("17_Custom_import")
farenheit = custom_import.temperature_converter(56)
print(f'Farenheit of 56 degree celcius is : {farenheit}')


# Recursive Function
# A function that calls itself again and again to complete a tasks until the condition was true is called recursive function
# Best Example is Factorial of a number
def factorial(number:float) -> float:
    if number == 1.0:
        return 1.0
    else:
        try:
            number = number * factorial(number - 1.0)
        except RecursionError:
            print(f'Type of Error : {RecursionError.__name__}')
            print(f'Maximum Recursion Depth Exceeds')
        else:
            return number


factorial_number = float(input("Enter the number for a factorial : "))
print(f'Factorial of {factorial_number} is : {factorial(factorial_number)}')
