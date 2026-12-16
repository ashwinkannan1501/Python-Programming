"""
Exception Handling in Python : 
--------------------------------
The Exceptions are the runtime errors that occurrs during program execution in python
Instead of immediately crashing the program while in execution stage, python allows developers to handle these errors using 'try', 'except', 'else' and 'finally' block.
Proper exception handling helps manage unexpected errors such as invalid user input, file not found errors, and network connectivity issues, allowing the program to continue running or gracefully terminate without crashing.

There are 2 types of errors in python :
1. Syntax Errors (Parsing Errors) : 
Mistakes in code syntax (eg. Missing :, Unmatched Paranthesis, etc)
Python catches these before the program runs and they cannot be caught with try-except block

2. Exceptions (Runtime Errors) :
Errors that occurrs while syntatically valid code is being executed (eg. Division by zero, File not found, etc)
This can be caught and handled cleanly using try-except block
"""


"""
1. The Complete try...except...else...finally structure
---------------------------------------------------------
Python handles exception using 4 keywords : try, except, else and finally
The try-except (or) try-finally block is strictly required . The Else-Finally block is optional

How the Execution Flow works :
-------------------------------
Step 1: Python enters the 'try' code block and runs the code line by line
Step 2: If an exception occurs, Python stops executing the 'try' block and jumps to the 'except' block. The 'else' block is skipped and the 'finally' block is executed (if present)
Step 3: If no exception occurs, Python skips the 'except' block and executes the 'else' block (if present) and then executes the 'finally' block (if present)
Step 4 : In Every Case , the 'finally' block is executed regardless of whether an exception occurred or not. This is useful for cleanup actions that must be performed, such as closing files or releasing resources.
"""
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

try: 
    # Code block to be written that might raise an exception
    division = first_number / second_number
except ZeroDivisionError:
    # This block of code will only execute if a specified exception occurs in the try block
    print(f"Error: Cannot divide by zero. {second_number} is not a valid divisor.")
    print(f"Exception Type: {ZeroDivisionError.__name__}")
else:
    # This block of code will only execute if no exception occurs in the try block
    print(f'Division Result: {division}')
finally:
    # This block of code will always execute, regardless of whether an exception occurred or not
    print("Program execution completed without any failure.")


"""
2. Handling Multiple Exceptions : 
----------------------------------
A single 'try' block can fail in different ways . You can handle error types individually or group related errors together 

A. Multiple Except Blocks (Different Responses) :
---------------------------------------------------
Python checks except block from top to bottom and executes only the 1st matching handler
Note : Always place more specific exceptions before more general ones. 
"""
try:
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))
    division = first_number / second_number
except ValueError:
    print("Error: Invalid input. Please enter valid integers.")
    print(f'Exception Type: {ValueError.__name__}')

except ZeroDivisionError:
    print(f"Error: Cannot divide by zero. {second_number} is not a valid divisor.")
    print(f'Exception Type: {ZeroDivisionError.__name__}')

except Exception:
    print("Error: An unexpected error occurred.")
    print(f'Exception Type: {Exception.__name__}')

else:
    print(f'Division Result: {division}')

finally:
    print("Program execution completed without any failure.")

"""
B. Grouping Exceptions in a tuple (Same Response) :
---------------------------------------------------
When multiple exception types requires the exacy same recovery logic, group them inside paranthesis
"""
dictionary = {'a':1, 'b':2, 'c':3}
key = input("Enter a key to access the dictionary: ")
try:
    value = dictionary[key]
    
except (KeyError, IndexError, TypeError, Exception) as exception:
    print(f'Error Type : {exception.__dict__}')
    
    print(f'Invalid Key : {key} is not present in dictionary. Please enter the correct key to access it\'s value')
else:
    print(f"Value for key '{key}': {value}")
finally:
    del dictionary

"""
3. Why Else and Finally block matters? : 
-----------------------------------------
The Purpose of Else :
----------------------
Placing follow up code in else block , keeps the try block minimal, ensuring do not accidentally catch an exception raised by code , you didn't intent to guard

The Purpose of finally : 
-------------------------
The finally block guarantees cleanup operations-like closing file , releasing network sockets and closing database connections-regardless whether the operation succeeds or crashed
"""
try:
    f = open("data.txt", "r")
except FileNotFoundError:
    print("File does not exist.")
else:
    # Only runs if open() succeeded; errors in f.read() won't be misattributed
    content = f.read()
    print(content)
    f.close()


connection_open = False
try:
    connection_open = True
    print("Running query...")
    raise RuntimeError("Database timeout")
except RuntimeError as e:
    print(f"Handled error: {e}")
finally:
    if connection_open:
        connection_open = False
        print("Database connection closed safely.")

"""
4. Raised Exception Manually : 
--------------------------------
'raise' keyword is used to raise the exception manually
You can deliberately trigger an exception using 'raise' keyword when your program encounters invalid data or broken business rule

SYNTAX : 
--------
raise ExceptionType("Descriptive Error Message")
"""
# try:
#     number = int(input("Enter a number: "))
# except ValueError:
#     raise ValueError("Number should be of integer data type")
# else:
#     print(f'Number: {number}')
# finally:
#     print("Program Terminates")

"""
5. Python's Exception Hierarchy and Common Built-in Types : 
------------------------------------------------------------
Every Exception in python is an object inheriting from 'BaseException'

BaseException
 ├── SystemExit          (triggered by sys.exit())
 ├── KeyboardInterrupt   (triggered by Ctrl+C)
 └── Exception           <-- Standard runtime errors inherit from here
      ├── ArithmeticError
      │    └── ZeroDivisionError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── ValueError
      ├── TypeError
      ├── NameError
      ├── AttributeError
      └── OSError
           ├── FileNotFoundError
           └── PermissionError

Common Builtin Exceptions : 
----------------------------
Exception	                        When It Occurs	                                Example Trigger
ZeroDivisionError	                Dividing or modulo by zero	                    10 / 0
ValueError	                        Correct data type, but inappropriate value	    int("abc")
TypeError	                        Operation applied to an incompatible type	    "5" + 5
IndexError	                        Sequence index out of range	                    [1, 2][5]
KeyError	                        Dictionary key does not exist	                {"a": 1}["z"]
NameError	                        Local or global variable name is undefined	    print(unknown_var)
AttributeError	                    Accessing a non-existent attribute/method	    "hi".append("!")
FileNotFoundError	                Trying to open a file that doesn't exist	    open("missing.txt")
ImportError / ModuleNotFoundError	Failing to import a module or symbol	        import non_existent_mod


6. Best Practices and Pitfalls to avoid : 
------------------------------------------
i. Never use a bare 'except' : Writing 'except' without specifying a class catches "BaseException" - including "KeuboardInterrupt (Ctrl+C)" & "SystemExit", making program impossible to stop normally . Always use specific Exception Types or at minimum level 'except Exception as e:'

ii. Keep the 'try' block focused : Wrap only the specific lines , likely to fail

iii. Avoid silently swallowing errors: Writing except Exception: pass hides bugs and makes debugging a nightmare. At a minimum, log the exception or handle it explicitly.

iv. Follow EAFP ("Easier to Ask for Forgiveness than Permission"): Python favors attempting an operation inside try-except rather than writing bulky pre-checks (if key in dict: or if os.path.exists():), which also avoids race conditions when working with files.
"""
    
