"""
Looping statement : 
--------------------
The Looping statement in python repeatedly executes a block of code as long as condition holds (or) until every item in an iterable has been

Unlike C-like languages that rely on manual counter increments "for (int i=0;i<n;i+2)", python loops are designed around iteration protocol and boolean conditions

Python provides 2 primary looping construct : for and while loops , along with loop control statements (break, contue , pass and else clause)
"""

"""
1) The 'for' loop (Defintive Iteration) : 
------------------------------------------
The for loop iterates sequentially over the elements of any iterable objects (such as list, tuple , range, sets , dictionary, string and file stream)
Use the 'for' loop whnen you know the collection of number of iteration in advance

SYNTAX : 
---------
for <item> in <iterable> :
    # code block to be executed one per item
"""

# A. Iterating Over Sequence and Ranges
# Iterating over a list 
tech_fields = ["Developer", "Tester", "Devops", "Sales Exective", "HR", "Backend Engineer", "UI/UX Designer"]
for field in tech_fields:
    print(f'Field {tech_fields.index(field)+1} : {field}')

# Iterating over a numeric range 
for index in range(0, 6, 2):
    print(f'Tech Field {index+1} : {tech_fields[index]}')

# B. Iterating Over a Dictionary
candidate_details = {
    "name" : "Ashwin Kannan",
    "age" : 25,
    "college" : "Panimalar Engineering College",
    "qualification" : "B.E CSE",
    "role" : "SRE Engineer"
}
for (key, value) in candidate_details.items(): # Unpacking keys and values simultaneously using .items() method
    print(f'{key} -> {value}')

"""
2) While loop (Indefinite / Condition Controlled Iteration)
------------------------------------------------------------
A while loop repeately executes the block of code as long as specific boolean condition remains True
Only use while loop when the exact number of iterations is unknown beforehand (Eg. Waiting for a valid user input or polling a state)

SYNTAX :
---------
while <boolean_condition>:
    # Code block executed while condition is True
    # Must update state so condition eventually becomes False (if failed to do so , the boolean condition never becomes false and the while loops runs infinitely until manual interruption occus (cmd+c/ctrl+c))
"""
# A. Counter Controlled While Loop 
# Count number from 1 to 45 & Increment by 5
count = 1
while count <= 45:
    print(f'Count Value : {count}')
    count += 5 # Crucial: updates condition variable to prevent infinite loop

# B. Event or sentinel controlled while loop
# count = 1
# while count <= 45:
#     print(f'Count Value : {count}')
# ⚠️ Infinite Loop Warning: If the condition never becomes False (for example, forgetting count += 1), the loop runs forever until interrupted (Ctrl + C) or stopped with a break statement.

"""
Loop Control Statements : 
-------------------------
The Loop Control Statement alter the normal sequential execution inside a loop
"""
# Break (Early Exit) : Immediately terminates the inner most loop and jumps to the next line after the loop
for field in tech_fields:
    if 'HR' in field:
        break # break commands forcefully quits / exits the block of code
    else:
        print(f'Field {tech_fields.index(field)+1} : {field}')

# continue (skipping iteration) : Skips the remaining item/statement in the current iteration and jump straight to the next iteration
for field in tech_fields:
    if 'Devops' in field:
        continue # continue commands forcefully skips that particular iteration and moves to next iteration
    else:
        print(f'Field {tech_fields.index(field)+1} : {field}')

# pass (Structural Placeholder) : Null Operation -> Does Nothing. Prevents syntax error when loop body is intentionally empty 
for i in range(0, 6, 1):
    pass #Loop executes without error; placeholder for future logic


"""
The else clause on loops (while-else and for-else loops) :
-----------------------------------------------------------
Attaching an 'else' block directly to the 'for' or 'while' loop
Rule : The 'else' block of the looping statement executes only if the loop completed normally without encountering a break statement
If the loop exists via break, the else block is skipped

SYNTAX : 
---------
for item in iterable:
    if search_condition:
        break
else:
    # Executed ONLY if the loop never hit 'break'
"""
domain = "Civil Engineer"
for field in tech_fields:
    if domain in field:
        break 
    else:
        print(f'Field {tech_fields.index(field)+1} : {field}')
else:
    print(f'{domain} is not in {tech_fields}')


"""
Nested Loops : 
--------------
A loop inside an another loop is called nested loops
For every single iteration of the outer loop, the inner loop runs completely from start to finish

SYNTAX : 
---------
for outer_var in outer_iterable:
    for inner_var in inner_iterable:
        # Executed len(outer) * len(inner) times
"""
for row in range(1, 4):
    for col in range(1, 4):
        print(f"{row * col:2}", end=" ")
    print()  # Newline after each row