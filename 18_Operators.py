"""
Operators :- 
-------------
Operators in python are special symbols or keywords that perform operations on values and variables (called operands).
For Example , '10 + 5', '+' is the operator, and 10 & 5 are operands


1. Arithmetic Operators :-
--------------------------
Arithmetic Operators , performs mathematical calculations on numeric values (int, float, complex). 
Some like '+' and '*' also work on sequences (strings, lists, tuples) for concatenation and repetition.

"""

print("------------- Arithmetic Operators -------------")
number1 = float(input("Enter the 1st number : ")) 
number2 = float(input("Enter the 2nd number : "))
additon = number1 + number2 # Addition of 2 or more numbers
subtraction = number1 - number2 # Subtraction of 2 or more numbers
multiplication = number1 * number2 # Multiplication of 2 or more numbers
try:
    division = number1 / number2 # Division of 2 or more numbers
except ZeroDivisionError:
    division = "Can't divide by 0" 
floor_division = number1 // number2 # Floor Division (returns the quotient without the remainder) of 2 or more numbers
modulus = number1 % number2 # Modulus (returns reminder value)of 2 or more numbers
exponent = number1 ** number2 # Exponentiation (raises first number to the power of second number) of 2 or more numbers

print(f'{number1} + {number2} = {additon}')
print(f'{number1} - {number2} = {subtraction}')
print(f'{number1} * {number2} = {multiplication}')
print(f'{number1} / {number2} = {division}')
print(f'{number1} // {number2} = {floor_division}')
print(f'{number1} % {number2} = {modulus}')
print(f'{number1} ** {number2} = {exponent}')

"""
2. Comparison (Relational) Operators :-
-----------------------------------------
The Comparison Operators compares 2 or more values and always returns a boolean value (True or False).

"""

print("------------- Comparison Operators -------------")
greater_than = number1 > number2
less_than = number1 < number2
greater_than_equal = number1 >= number2
less_than_equal = number1 <= number2
equal_to = number1 == number2
not_equal_to = number1 != number2

print(f'{number1} > {number2} = {greater_than}') # Returns True if number1 is greater than number2, else False
print(f'{number1} < {number2} = {less_than}') # Returns True if number1 is less than number2, else False
print(f'{number1} >= {number2} = {greater_than_equal}') # Returns True if number1 is greater than or equal to number2, else False
print(f'{number1} <= {number2} = {less_than_equal}') # Returns True if number1 is less than or equal to number2, else False
print(f'{number1} == {number2} = {equal_to}') # Returns True if number1 is equal to number2, else False
print(f'{number1} != {number2} = {not_equal_to}') # Returns True if number1 is not equal to number2, else False

"""
3. Logical Operators :-
------------------------
The Logical Operators , combines confitional statements and control decision-making in your code. It returns a boolean value (True or False) based on the evaluation of the operands.
"""
print("------------- Logical Operators -------------")
logical_and = greater_than and less_than # Returns True if both operands are True, else False
logical_or = greater_than or less_than # Returns True if at least one operand is True, else False
logical_not = not greater_than # Returns True if operand is False. Returns False if operand is True.

print(f'{greater_than} and {less_than} = {logical_and}')
print(f'{greater_than} or {less_than} = {logical_or}')
print(f'not {greater_than} = {logical_not}')

# Short-Circuit Evaluation : Python stops evaluating 'and'/'or' expressions as soon as the result is determined and returns actual operand that determined the result. This can be useful for avoiding unnecessary computations or preventing errors.
# 'and' returns the first falsy value, or the last value if all are truthy
print(0 and "Hello")         # 0       (stops immediately at 0)
print("Hi" and 42)           # 42      (both truthy, returns last operand)

# 'or' returns the first truthy value, or the last value if all are falsy
username = ""
display_name = username or "Guest"
print(display_name)          # 'Guest' (common fallback pattern)

# 'not' always returns a strict bool
print(not [])                # True    (empty list is falsy)

"""
4. Assignment Operators :-
------------------------
The Assignment Operators , bindas values to the variables.
Compound assignment operators combine an arithmetic or bitwise operation with assignment, allowing you to update a variable's value in place.
"""
print("------------- Assignment Operators -------------")
first_number = 10
print(f'Initial value: first_number = {first_number}')
first_number += 5
print(f'After += 5: first_number = {first_number}')
first_number -= 3
print(f'After -= 3: first_number = {first_number}')
first_number *= 2
print(f'After *= 2: first_number = {first_number}')
first_number /= 4
print(f'After /= 4: first_number = {first_number}')
first_number //= 2
print(f'After //= 2: first_number = {first_number}')
first_number %= 3
print(f'After %= 3: first_number = {first_number}')
first_number **= 2
print(f'After **= 2: first_number = {first_number}')    

"""
5. Bitwise Operators :-
------------------------
The Bitwise Operators , acts directly on integers at the binary level, manipulating individual bits of the operands.
Python converts the integers to their binary representation, applies the operations bit by bit, and returns the result as a decimal integer
"""
print("------------- Bitwise Operators -------------")
a = 12  # 0b1100
b = 10  # 0b1010

print(a & b)    # 8   (0b1000) # & -> bitwise and operator : '1' if both bits are '1', else '0'
print(a | b)    # 14  (0b1110) # | -> bitwise or operator : '1' if at least one bit is '1', else '0'
print(a ^ b)    # 6   (0b0110) # ^ -> bitwise xor operator : '1' if bits are different, else '0'
print(~a)       # -13 (Two's complement: -(x + 1)) # ~ -> bitwise not operator : flips the bits (0s to 1s and 1s to 0s)
print(a << 2)   # 48  (12 * 2^2) # << -> left shift operator : shifts bits to the left, filling with 0s on the right (equivalent to multiplying by 2^n)
print(a >> 2)   # 3   (12 // 2^2) # >> -> Right Shift Operator : shifts bits to the right, discarding bits on the right (equivalent to integer division by 2^n)

# Practical trick: check if a number is even or odd using bitwise AND
n = 7
print("Odd" if (n & 1) else "Even")  # Odd (last bit of odd numbers is always 1)

"""
6. Membership Operators :-
------------------------
'in' and 'not in' are the membership operators in python.
It checks whether a value or variable is found in a sequence (string, list, tuple, set, dictionary, range) and returns a boolean value (True or False).
"""
print("------------- Membership Operators -------------")
# Strings (checks for substrings)
print("cat" in "concatenate")       # True - in : Returns True if the substring is found in the string, else False
print("dog" not in "concatenate")   # True - not in : Returns True if the substring is NOT found in the string, else False

# Lists, Tuples, and Sets
nums = {10, 20, 30}
print(20 in nums)                   # True (O(1) lookup in sets vs O(n) in lists)

# Dictionaries (checks KEYS only, not values)
user = {"name": "Alice", "role": "Admin"}
print("name" in user)               # True  (checks keys)
print("Alice" in user)              # False ('Alice' is a value, not a key)
print("Alice" in user.values())     # True  (explicitly checks values)

"""
7. Identity Operators :-
------------------------
'is' and 'is not' are the identity operators in python.
It compares the memory address of 2 or more objects - checking whether 2 or more variables reference the exact same object in memory (not just equal values) and returns a boolean value (True or False).

Cruicial Distinction :-
--------------------------
== (Equality) : Checks if 2 objects have the same value
is (Idetity) :  Checks if 2 variables points to the same memory location (i.e., the same object)
"""
print("------------- Identity Operators -------------")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(list1 == list2)      # True  (identical values)
print(list1 is list2)      # False (two separate list objects in memory) : is : Returns True if both operands refer to the same object in memory, else False
print(list1 is list3)      # True  (both point to the exact same object) 
print(list1 is not list2)  # True  :is not : Returns True if both operands do NOT refer to the same object in memory, else False

# Primary best-practice use case: checking for None
result = None
if result is None:
    print("No result yet.")

"""
Note : Never Use 'is' operator to compare values of immutable data types (like int, float, str, tuple) because Python may cache small integers and intern strings, leading to unexpected results. Always use '==' for value comparison.
"""

"""
Operators Precedence and Associativity :-
--------------------------------------
When an expression contains multiple operators, Python evaluates them in the following priority order (from highest to lowest). Operators with the same precedence are evaluated based on their associativity (left-to-right or right-to-left).
1. Parentheses ( ) : Highest precedence, used to group expressions and override default precedence.
2. Exponentiation ( ** ) : Right-to-left associativity.
3. Unary plus and minus ( +x, -x ) : Right-to-left associativity
4. Multiplication, Division, Floor Division, Modulus ( *, /, //, % ) : Left-to-right associativity
5. Addition and Subtraction ( +, - ) : Left-to-right associativity
6. Bitwise Shift Operators ( <<, >> ) : Left-to-right associativity
7. Bitwise AND ( & ) : Left-to-right associativity
8. Bitwise XOR ( ^ ) : Left-to-right associativity
9. Bitwise OR ( | ) : Left-to-right associativity
10. Comparison Operators ( ==, !=, >, <, >=, <= ) : Left-to-right associativity
11. Identity Operators ( is, is not ) : Left-to-right associativity
12. Membership Operators ( in, not in ) : Left-to-right associativity
13. Logical NOT ( not ) : Right-to-left associativity
14. Logical AND ( and ) : Left-to-right associativity
15. Logical OR ( or ) : Left-to-right associativity

"""

