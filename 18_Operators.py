"""
Operators :- 
-------------
"""

print("------------- Arithmetic Operators -------------")
number1 = float(input("Enter the 1st number : ")) 
number2 = float(input("Enter the 2nd number : "))
additon = number1 + number2
subtraction = number1 - number2
multiplication = number1 * number2
try:
    division = number1 / number2
except ZeroDivisionError:
    division = "Can't divide by 0" 
floor_division = number1 // number2
modulus = number1 % number2
exponent = number1 ** number2

print(f'{number1} + {number2} = {additon}')
print(f'{number1} - {number2} = {subtraction}')
print(f'{number1} * {number2} = {multiplication}')
print(f'{number1} / {number2} = {division}')
print(f'{number1} // {number2} = {floor_division}')
print(f'{number1} % {number2} = {modulus}')
print(f'{number1} ** {number2} = {exponent}')

print("------------- Comparison Operators -------------")
greater_than = number1 > number2
less_than = number1 < number2
greater_than_equal = number1 >= number2
less_than_equal = number1 <= number2
equal_to = number1 == number2
not_equal_to = number1 != number2

print(f'{number1} > {number2} = {greater_than}')
print(f'{number1} < {number2} = {less_than}')
print(f'{number1} >= {number2} = {greater_than_equal}')
print(f'{number1} <= {number2} = {less_than_equal}')
print(f'{number1} == {number2} = {equal_to}')
print(f'{number1} != {number2} = {not_equal_to}')

print("------------- Logical Operators -------------")
logical_and = greater_than and less_than
logical_or = greater_than or less_than
logical_not = not greater_than

print(f'{greater_than} and {less_than} = {logical_and}')
print(f'{greater_than} or {less_than} = {logical_or}')
print(f'not {greater_than} = {logical_not}')

# 'and' returns the first falsy value, or the last value if all are truthy
print(0 and "Hello")         # 0       (stops immediately at 0)
print("Hi" and 42)           # 42      (both truthy, returns last operand)

# 'or' returns the first truthy value, or the last value if all are falsy
username = ""
display_name = username or "Guest"
print(display_name)          # 'Guest' (common fallback pattern)

# 'not' always returns a strict bool
print(not [])                # True    (empty list is falsy)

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

print("------------- Bitwise Operators -------------")
a = 12  # 0b1100
b = 10  # 0b1010

print(a & b)    # 8   (0b1000)
print(a | b)    # 14  (0b1110)
print(a ^ b)    # 6   (0b0110)
print(~a)       # -13 (Two's complement: -(x + 1))
print(a << 2)   # 48  (12 * 2^2)
print(a >> 2)   # 3   (12 // 2^2)

# Practical trick: check if a number is even or odd using bitwise AND
n = 7
print("Odd" if (n & 1) else "Even")  # Odd (last bit of odd numbers is always 1)

print("------------- Membership Operators -------------")
# Strings (checks for substrings)
print("cat" in "concatenate")       # True
print("dog" not in "concatenate")   # True

# Lists, Tuples, and Sets
nums = {10, 20, 30}
print(20 in nums)                   # True (O(1) lookup in sets vs O(n) in lists)

# Dictionaries (checks KEYS only, not values)
user = {"name": "Alice", "role": "Admin"}
print("name" in user)               # True  (checks keys)
print("Alice" in user)              # False ('Alice' is a value, not a key)
print("Alice" in user.values())     # True  (explicitly checks values)

print("------------- Identity Operators -------------")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(list1 == list2)      # True  (identical values)
print(list1 is list2)      # False (two separate list objects in memory)
print(list1 is list3)      # True  (both point to the exact same object)
print(list1 is not list2)  # True

# Primary best-practice use case: checking for None
result = None
if result is None:
    print("No result yet.")
