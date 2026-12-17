"""
Lambda Functions : 
A lambda function in Python is a small, one-line, unnamed (anonymous) function.
Analogy : hink of a normal def function as a named recipe card you save in a drawer so you can reuse it anytime. A lambda function is like scribbling a quick 1-step note on a napkin for a single moment—you don't need to name it or file it away because you only need it right there on the spot.
"""

#SYNTAX def vs lambda
# Normal Function (def keyword)
def addition(num1, num2):
    return num1 + num2
first_number = 67
second_number = 78
print(addition(num2=second_number, num1=first_number))

# Lambda Function 
# Syntax : lambda <argument(s)> : <expression>
add = lambda first_number, second_number : first_number + second_number
print(add(second_number=second_number , first_number=first_number))
# Explanation
# lambda  arguments  :  single_expression
#   │         │                 │
#   │         │                 └─ Automatically returned (no 'return' keyword allowed)
#   │         └─────────────────── Inputs (0, 1, or more, separated by commas)
#   └───────────────────────────── Keyword that starts the anonymous function

"""
2. Why Do People Use lambda? (Where It Actually Shines) : 
Assigning a lambda to a variable (add = lambda a, b: a + b) is actually not how lambdas are usually used—in fact, PEP 8 recommends using def if you're going to give a function a name.
Lambdas shine when you pass a tiny function as an argument into another function, such as sorted(), filter(), or map().
"""

# A. Sorting Cutom Data with sorted()
# Suppose you have a list of (name, score) tuples and want to sort by score (index 1), not by name:
students = [("Karthick", 45), ("Sandeep", 67), ("Ashok", 89)]
print(sorted(students)) # Using normal sorted function - Will Sort based on 0th index value
print(sorted(students, key=lambda students:students[1])) # Sorted using index 1 - using lambda function inside sorting() function

# Without lambda, you'd have to write a separate def get_score(student): return student[1] function just to use it once.

# B. Filtering items with filter() keyword
# Filter the even numbers in the list 
number_list = [234, 67, 89, 46, 87, 56, 90, 100]
print(f'The Numbers in the list are : {number_list}')
print(f'Even numbers in the list are : {list(filter(lambda number:number%2==0, number_list))}')

#C. Transforming items with map() function
# Square every number in a list 
print(f'Squaring every number in the list are : {list(map(lambda number:number ** 2, number_list))}')

# Note: For map and filter, Pythonic list comprehensions like [x ** 2 for x in numbers] are often even easier to read

"""
3) Key Rules & Limitations of lambda : 
-> Only ONE expression: You cannot write multi-line logic, for loops, while loops, or variable assignments inside a lambda.
-> Implicit return: The result of the expression is returned automatically—writing return inside a lambda causes a SyntaxError.
-> Supports default & keyword arguments just like def:

Quick Rule of Thumb : 
-> Use lambda when you need a quick, throwaway, single-expression function inside another function (like key=... in sorted()).
-> Use def whenever the logic needs multiple lines, conditionals/loops, a docstring, or reuse across multiple places.
"""
