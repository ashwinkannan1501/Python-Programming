"""
Type Annotations : 
-------------------
Type Annotations (often called type hints) in python are optional labels , you attach to variables , function arguments and return values to show what type of data they are expected to hold

Analogy : Think of them like sticky notes on your code: they help humans (and tools like VS Code or type checkers) understand what goes in and what comes out, without changing how Python actually runs your program.
"""

# 1. Basic Examples
# Variables
# SYNTAX : 
# <variable_name> : <data_type> = <value>
name: str = "Ashwin Kannan"
age: int = 26
college: str = "Panimalar Engineering College"
years_of_experience: int = 3
fruits : list[str] = ["Apple", "Banana", "Orange", "Watermelon", "Pineapple"]

candidate: dict[str, int] = {"a":1, "b":2, "c":3}

print(f'Name : {name}')
print(f'Age : {age}')
print(f"College : {college}")
print(f'Total Years of Experience : {years_of_experience}')
print(f'Fruits List : {fruits}')
print(f'Candidate Dictionary Items : {candidate.items()}')

age = "sadv"
print(age)


# Annotations in Functions (Parameters and Return Types)
# Use a : for Parameters and -> for return value
def fruits(items: list[str]) -> None:
    for item in items:
        print(f'Fruit {items.index(item)+1} : {item}')        

fruits_lists: list[str] = ["Watermelon", "Papaya", "Apple", "Pomogrante", "Banana", "Orange"]
fruits(fruits_lists)

# Here items - parameter
# Colon (:) - Separator betweeen parameter and data type annotations
# list[str] - Specifying Explicitly Data Type
# -> - Denoting the segregation between parameter type and return value type
# None - Return value Type

# 2. Collections (List , Dictionaries and Optional Values) : 
# For lists, dictionaries, or values that might be None, you can write the container type along with what's inside:
number_list: list[int] = [88, 78, 90, 56, 34]
test_result: dict[str, int] = {
    "Alice" : 98,
    "Bob" : 67, 
    "Gowtham" : 78, 
    "Ashok" : 89
}
name_set: set[str] = {"Ashwin", "Alice", "Bob", "Ashok", "Bob", "Gowtham", "Ashwin"}
print(f'Number List : {number_list}')
print(f'Test Result : {test_result}')
print(f'Names : {name_set}')

optional_value : str | None = None
print(f"Optional Value : {optional_value}")
optional_value = "Optional Value"
print(f'Optional Value : {optional_value}')

# Note : The list[...], dict[...], and | syntax works cleanly in modern Python 3.9+ / 3.10+

"""
3. Python Ignores them at runtime : 
Unlike strict languages (such as Java or C++), Python does not crash just because you passed the wrong type when a type annotation is present:

Why? Because Python is still dynamically typed. Type annotations are used by:
-> Your editor (like VS Code): Gives smarter autocomplete and catches typos early.
-> Type checkers (like mypy or pyright): Scan your code before running to spot type mismatches.
-> Teammates (and future you): Make functions much easier to read at a glance.

4. When to use VS when to skip them ? : 
Great for: Functions you write often, team/shared code, larger scripts, and complex data structures.
Skip when: Writing a quick 5-line test script or simple throwaway loop where the type is already obvious.
"""