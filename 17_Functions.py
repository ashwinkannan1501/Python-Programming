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
"""

print("-------------- Addition Program ------------------")
number_1 = float(input("Enter the 1st number : "))
number_2 = float(input("Enter the 2nd number : "))

# Function with argument/parameter and with return type
# Keyword Arguments : Matched Explicitly by parameter name, allowing arguments to be passed in any order 
def addition(first_number, second_number):
    addition_result = first_number + second_number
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


# Default Arguments : 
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
print(artithmetic_calculation(num2=second_number, num1=first_number))

# Arbitary positional arguments (*args)
# Collects any no of extra positional arguments into a tuple
def student_details(*student):
    print(student)
student_details("Ashwin Kannan", 25, "CSE", "BE", "Panimalar Engineering College")

# Arbitary Keyword Arguments (**kwargs)
# Collects any number of extra keyword arguments into a dictionary
def profile_build(**information):
    print(information)
profile_build(name="Ashwin Kannan", state="TamilNadu", city="Chennai", motherTongue="Tamil", age=25)
