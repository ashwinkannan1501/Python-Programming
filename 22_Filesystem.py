"""
Filesystem in Python : 
-----------------------
File Handling in python involves reading data from files and writing data to files
It allows program to interact with files, stored on computer's storage
You can open files in different modes like read, write or append and then perform operations like reading the entire file content rwading line by line, or writing new data
A common use case is working with structured data, and python provides built in modules like json to easily read and write data in JSON format, which frequently used for data exchange

In Python , the filesystem concept revolves around how python involves with files, directories (folders), paths, and operating system storage
Rather than treating files as simple text boxes, python gives you structured abstraction to locate paths, open and close streams safely, read/write the text/binary data and nvigate/manipulate folders

1. File Path and 'pathlib' module (The Modern Standard) : 
----------------------------------------------------------
Each file or folder lives in a specific Absolute or Relative path
Different OS use different separator symbols (like \ on windows , / on mac and linux)
Python's built-in imports (pathlib.Path) class module represents paths as smart objects rather than raw strings, handling slash joining and cross-platform behavior cleanly.

2. Opening Files and Context Managers using 'with' keyword:
------------------------------------------------------------
To read from or write to a file, Python opens a file object (a stream connected to OS)
Always use a 'with' statement (context manager) so python automatically closes the file and flushes buffer - even if an exception occurs halfway through

SYNTAX : 
---------
with open(file_path, mode="r", encoding="utf-8") as file:
    # Work with 'file' inside this block
# File is automatically closed here

Common File Modes : 
------------------
i.  'r' -> read (default mode) : Opens an existing files for reading ; raises 'FileNotFoundError' if file doesn't exists in given path
ii. 'w' -> write : Opens the file for writing; Creates a new file and writes the content if file doesn't already exists ; overwrites the file if file already exists
iii. 'a' -> append : Opes the file for writing content at the end without erasing existing content ; creates the new file and write the content if the file doesn't already exists
iv. 'x' -> Exclusive create : Creates a new file and opens it for writing, but fails if the file already exists ; throws 'FileExistError' exception
v. 'r+'/'w+'/'a+' : Read and Write Variants
vi. 'b' : binary mode - 'rb' for reading in binary mode , 'wb' for writing in binary mode , 'ab' for appending content in binary mode

"""

# Program to read & print the content on a file
import pathlib
file_path = pathlib.Path("21_Lambda_Functions.py")
try:
    with file_path.open('r', encoding='utf-8') as file_handle:
        file_content = file_handle.read()
except FileNotFoundError:
    print(f'File "{file_path}" not found \nError Type : {FileNotFoundError.__name__}')
else:
    print(f'The Contents of the file named "{file_path}" is given below : \n{file_content}')
finally:
    print(f'The Program executed completely 🙌🎉🍾')


# Current Working Directory 
pwd = pathlib.Path.cwd() # cwd() methods returns the current working directory
print(f"Present Working Directory : {pwd}")
print(f"Parent Folder : {pwd.parent}")
print(f"File Name : {pwd.name}")
print(f"Is {pwd} exists ? : {pwd.exists()}")
print(f"File Extension ? : {pwd.suffix}")
print(f'File Stem ? (no ext) : {pwd.stem}')

# 3. Reading and Writing Files : Writing and Appending Text

# Creating a new file and Writing Content
file_path = pathlib.Path("/Users/ashwinkannan1501/Career_Upgrade/Python-Programming/demo_text_file.txt")
file_content = """
Hello All! This is Ashwin Kannan,
Working in a corporate company and getting decent 6 figure salary 
Currently learning and practicing python's filesystem concept
Thank You!
"""
with file_path.open('w+t', encoding='utf-8') as file_write:
    file_write.write(file_content)
    file_write.seek(0) # Rewinding cursor to the start of the file to make it file read comfortable
    file_read = file_write.read()
    print(f'The Content present in the file are : \n{file_read}')

# Appending new content without losing existing file
appending_content = """
I was studied in Panimalar Engineering College
Degree : B.E
Course : CSE
Joining year : 2019
Passed Out Year : 2023
"""
with file_path.open("a+", encoding='utf-8') as file_append:
    file_append.write(appending_content)
    file_append.seek(0) # Moving the Cursor to the start of the line 
    read_file = file_append.read()
    print(f'The Content in the file Name {file_path.name} are given below : \n {read_file}')


# 3. reading text (Common Patterns)
# a. Reading entire file as one string
with file_path.open('r', encoding='utf-8') as filesystem:
    read_file = filesystem.read()
    print(f'File Content :\n {read_file}')
    filesystem.seek(0)
    lines_list = filesystem.readlines()
    print(f'File Content is : \n {lines_list} ')

# Working with binary files (rb / wb) : 
# Binary mode reads and writes raw bytes without text decoding or newline translation - essential for images, audio, ZIP archives or custom binary formats

# Copy raw bytes from one file to another
source_file = pathlib.Path("/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-18 at 15.08.57.jpeg")
destination_file_path = pathlib.Path("/Users/ashwinkannan1501/Career_Upgrade/Python-Programming/MyImage.jpeg")

with source_file.open('rb') as src , destination_file_path.open('w+b') as dst:
    copying_file = src.read()
    dst.write(copying_file)
    dst.seek(0)
    destination_file = dst.read()

"""
4. File Positioning & Buffering (seek, tell, flush): 
-----------------------------------------------------
Any open filestream tracks a cursor position (byte offset) inside the file

i. file.tell() -> Returns the current cursor byte position
ii. file.seek(offset, whence=0) -> Moves the cursor (wehence=0 from start, 1 from current cursor position and and 2 from end of line)
iii. file.flush() -> Forces buffer writes out to the OS immediately before the with block exists

"""
with file_path.open('r', encoding='utf-8') as file_open:
    # As soon as file opens , it tracks the cursor position byte by byte (line by line) to the offset , both in reading , writing and appending modes
    print(f'\nCurrent Curosr Position before reading the file content : {file_open.tell()}')
    file_content = file_open.read()
    print(file_content)
    print(f'Current Cursor Position After reading the file content : {file_open.tell()}')

    # Moving the cursor back to index 14 and read the text from index 38 to end
    print(f'IS this file seekable ? : {file_open.seekable()}')
    file_open.seek(38) # Cursor moves to index 38
    print(f'\n New File Content : \n {file_open.read()}')
# File streams closes automatically outside of the with statement 

"""
5. Navigating Directories and Manipulating Files : 
--------------------------------------------------
Beyond reading and writing file contents, filesystem work often involves creating folders, listing files, pattern matching, moving/renaming or deleting items

Moving , Renaming , Copying & Deleting : 
-----------------------------------------
i. path.rename (target) : Moves or renames a file or directory.
ii. shutils.copy2(src, dst) / shutils.copytree(src, dst): Copies files (preserving metadata) or entire directory trees.
iii. path.unlink(missing_ok=True) : Deletes a single file
iv. path.rmdir() : Deletes a empty directory . Throws Error if any files/folders presented in directory
v. shutil.rmtree(dir_path) : Deletes the entire directory and all it's files and contents if present
"""
# Directory listing , creating and globbing (pathlib)

# Renaming Demo Text File.txt file
import shutil
original_file_name = pathlib.Path("/Users/ashwinkannan1501/Career_Upgrade/Python-Programming/practice_file.txt")
renamed_file_name = pathlib.Path("/Users/ashwinkannan1501/Career_Upgrade/Python-Programming/demo_text_file.txt")
try:
    pathlib.Path.rename(original_file_name, renamed_file_name)
except FileNotFoundError:
    print(f'Type of Error is : {FileNotFoundError.__name__}')
    print(f'{original_file_name.name} is not found in specified directory')
else:
    print("Successfully File Renamed")

# Copying Files
source_files_list = [
    '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-18 at 15.08.57.jpeg',
    '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.41 (1).jpeg',
    '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.41.jpeg',
    '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.42 (2).jpeg',
    '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.42 (1).jpeg',
    '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.42.jpeg',
    '/Users/ashwinkannan1501/Downloads/IMG20260201184744.jpg'
]
# source_files = pathlib.Path(
#     '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-18 at 15.08.57.jpeg',
#     '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.41 (1).jpeg',
#     '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.41.jpeg',
#     '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.42 (2).jpeg',
#     '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.42 (1).jpeg',
#     '/Users/ashwinkannan1501/Downloads/WhatsApp Image 2026-12-15 at 22.46.42.jpeg',
#     '/Users/ashwinkannan1501/Downloads/IMG20260201184744.jpg'
                            # )
destination_path = pathlib.Path("/Users/ashwinkannan1501/Pictures/Ashwin_Images")

for image in source_files_list:
    shutil.copy2(src=image, dst=destination_path)


# Deleting a file
file_path = pathlib.Path("/Users/ashwinkannan1501/Pictures/Ashwin_Images/IMG20260201184744.jpg")
try:
    pathlib.Path.unlink(missing_ok=True, self=file_path)
except NotADirectoryError : 
    print(f'File Not Found')
# Deleting an empty directory
empty_directory_path = pathlib.Path("/Users/ashwinkannan1501/Pictures/Ashwin_Images/Empty_Directory")
try:
    pathlib.Path.rmdir(empty_directory_path)
except FileNotFoundError:
    print(f'File Type : {FileNotFoundError.__name__}')
else:
    print("Folder deleted successfully")

# # Deletes the directory that contains files
# directory_path = "/Users/ashwinkannan1501/Pictures/Ashwin_Images"
# shutil.rmtree(path=directory_path)

"""
6. Common Filesystem pitfalls to avoid : 
------------------------------------------
a. Hardcoding OS Specific Slashes :
Avoid : "folder\\subfolder\\file.txt"
Do : Path("folder") / "subfolder" / "file.txt".

b.Assuming relative paths are relative to the script:
Relative paths resolve against the current working directory where you ran Python, not necessarily where the .py file is saved.
Use Path(__file__).resolve().parent when you need paths relative to the script itself.

c. Forgetting encoding="utf-8" argument: Relying on system default encoding can cause UnicodeDecodeError or UnicodeEncodeError across different machines.

d. Deleting directories blindly : Double-check paths before calling shutil.rmtree() so you never wipe out an unintended folder.
"""
