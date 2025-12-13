# PYTHON GUIDEBOOK
import os
os.system('cls')
CLR = {
    "RESET": "\033[0m",
    "BOLD": "\033[1m",
    "UNDER": "\033[4m",
    "CYAN": "\033[96m",
    "MAGENTA": "\033[95m",
    "YELLOW": "\033[93m",
    "GREEN": "\033[92m",
    "RED": "\033[91m",
    "BLUE": "\033[94m",
    "WHITE": "\033[97m",
    "BG_BLACK": "\033[40m",
    "BG_BLUE": "\033[44m",
    "BG_CYAN": "\033[46m",
}

# Header
print(f"{CLR['CYAN']}{CLR['BOLD']}█████ Python Code Companion █████{CLR['RESET']}")
print(f"{CLR['MAGENTA']}{'='*50}{CLR['RESET']}")

while True:
    os.system('cls')
    # Main categories with cyber style
    print(f"\n{CLR['YELLOW']}{CLR['BOLD']}CATEGORIES{CLR['RESET']}")
    print(f"{CLR['CYAN']}1. Basics{CLR['RESET']}")
    print(f"{CLR['CYAN']}2. Variables{CLR['RESET']}")
    print(f"{CLR['CYAN']}3. Data Types{CLR['RESET']}")
    print(f"{CLR['CYAN']}4. Strings{CLR['RESET']}")
    print(f"{CLR['CYAN']}5. Input & Output{CLR['RESET']}")
    print(f"{CLR['CYAN']}6. Operators{CLR['RESET']}")
    print(f"{CLR['CYAN']}7. If Statements{CLR['RESET']}")
    print(f"{CLR['CYAN']}8. Loops{CLR['RESET']}")
    print(f"{CLR['CYAN']}9. Lists{CLR['RESET']}")
    print(f"{CLR['CYAN']}10. Dictionaries{CLR['RESET']}")
    print(f"{CLR['CYAN']}11. Functions{CLR['RESET']}")
    print(f"{CLR['CYAN']}12. Modules{CLR['RESET']}")
    print(f"{CLR['CYAN']}13. File Handling{CLR['RESET']}")
    print(f"{CLR['CYAN']}14. Errors{CLR['RESET']}")
    print(f"{CLR['CYAN']}15. Quiz Time{CLR['RESET']}")
    print(f"{CLR['CYAN']}16. Try Coding{CLR['RESET']}")
    print(f"{CLR['RED']}0. Exit{CLR['RESET']}")
    

    num = input(f"\n{CLR['GREEN']}Select a Category ------> {CLR['RESET']}")

    if num == '0':
        print(f"{CLR['MAGENTA']}Exiting Python Guidebook. Goodbye! 👋{CLR['RESET']}")
        break  


# CATEGORY 1: BASICS with Cyber Style
    elif num == '1':
        os.system('cls')
        while True:  # Subtopics
            print(f"\n{CLR['MAGENTA']}{CLR['BOLD']}█████ BASICS SUBTOPICS █████{CLR['RESET']}")
            print(
            f"{CLR['CYAN']}1. What is Python?{CLR['RESET']}\n"
            f"{CLR['CYAN']}2. How Python works{CLR['RESET']}\n"
            f"{CLR['CYAN']}3. Installing Python{CLR['RESET']}\n"
            f"{CLR['CYAN']}4. Running Python files{CLR['RESET']}\n"
            f"{CLR['CYAN']}5. Print statement{CLR['RESET']}\n"
            f"{CLR['RED']}6. Go Back to Main Menu{CLR['RESET']}")

            num1 = input(f"\n{CLR['GREEN']}Choose what would you like to learn ------> {CLR['RESET']}")
            os.system('cls')

            if num1 == '1':
                print(
                f"\n{CLR['YELLOW']}Python is a powerful, high-level programming language.\n"
                "It is easy to read, write, and widely used for web development, data analysis, AI, and more.\n"
                f"{CLR['RESET']}")
            elif num1 == '2':
                print(
                f"\n{CLR['YELLOW']}Python works by interpreting code line by line.\n"
                "It follows object-oriented principles, allowing programs to be organized around objects.\n"
                f"{CLR['RESET']}")
            elif num1 == '3':
                print(
                f"\n{CLR['YELLOW']}Steps to download and install Python:\n"
                "1. Go to https://www.python.org/downloads/\n"
                "2. Choose the version for your operating system (Windows/Mac/Linux)\n"
                "3. Click 'Download Python'\n"
                "4. Run the installer\n"
                "5. Make sure to check 'Add Python to PATH' during installation\n"
                "6. Click 'Install Now' and wait for it to finish\n"
                "7. Verify installation by opening terminal/command prompt and typing 'python --version'\n"
                f"{CLR['RESET']}")
            elif num1 == '4':
                print(
                f"\n{CLR['YELLOW']}To run Python files:\n"
                "1. Save your Python code in a file with .py extension\n"
                "2. Open terminal or command prompt\n"
                "3. Navigate to the folder containing your file\n"
                "4. Type 'python filename.py' and press Enter\n"
                f"{CLR['RESET']}")
            elif num1 == '5':
                print(
                f"\n{CLR['YELLOW']}The print() function is used to display output.\n"
                "Example:\n"
                "print('Hello, World!')\n"
                f"{CLR['RESET']}")
            elif num1 == '6':  
                break
            else:
                print(f"\n{CLR['RED']}Invalid choice. Please try again.{CLR['RESET']}")

# CATEGORY 2: VARIABLES with Cyber Style
    elif num == '2':
        os.system('cls')
        while True:  # Subtopics
            print(f"\n{CLR['MAGENTA']}{CLR['BOLD']}█████ VARIABLES SUBTOPICS █████{CLR['RESET']}")
            print(
            f"{CLR['CYAN']}1. What variables are{CLR['RESET']}\n"
            f"{CLR['CYAN']}2. Naming rules{CLR['RESET']}\n"
            f"{CLR['CYAN']}3. Assigning values{CLR['RESET']}\n"
            f"{CLR['CYAN']}4. Updating variables{CLR['RESET']}\n"
            f"{CLR['RED']}5. Go Back to Main Menu{CLR['RESET']}")

            num1 = input(f"\n{CLR['GREEN']}Choose what would you like to learn ------> {CLR['RESET']}")
            os.system('cls')

            if num1 == '1':
                print(
                f"\n{CLR['YELLOW']}Variables are named locations in memory used to store data.\n"
                "They can hold numbers, text, or other types of information.\n"
                "Example:\n"
                "age = 20\n"
                "name = 'Sandra'\n"
                f"{CLR['RESET']}")
            elif num1 == '2':
                print(
                f"\n{CLR['YELLOW']}Naming rules for variables:\n"
                "1. Must start with a letter or underscore (_)\n"
                "2. Can contain letters, numbers, and underscores\n"
                "3. Cannot be a Python reserved keyword\n"
                "4. Case-sensitive (age and Age are different)\n"
                "5. Use meaningful names\n"
                "Examples of valid names: student_name, total_score, _count\n"
                "Examples of invalid names: 2ndScore, my-name, for\n"
                f"{CLR['RESET']}")
            elif num1 == '3':
                print(
                f"\n{CLR['YELLOW']}Assigning values to variables:\n"
                "Use the '=' operator, with the variable on the left and value on the right.\n"
                "Examples:\n"
                "x = 10       # assigns 10 to x\n"
                "name = 'Ana' # assigns 'Ana' to name\n"
                f"{CLR['RESET']}")
            elif num1 == '4':
                print(
                f"\n{CLR['YELLOW']}Updating variables:\n"
                "Variables can be updated by assigning a new value or performing operations on them.\n"
                "Examples:\n"
                "x = 5\n"
                "x = 10       # updated to 10\n"
                "x = x + 2    # now x is 12\n"
                "score = 50\n"
                "score += 10  # now score is 60\n"
                f"{CLR['RESET']}")
            elif num1 == '5':  
                break  
            else:
                print(f"\n{CLR['RED']}Invalid choice. Please try again.{CLR['RESET']}")

# CATEGORY 3: DATA TYPES
    elif num == '3':
        os.system('cls')
        while True:  # Subtopics
            print(
                "\nDATA TYPES SUBTOPICS"
                "\n1. Integer"
                "\n2. Float"
                "\n3. String"
                "\n4. Boolean"
                "\n5. Type conversion"
                "\n6. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                    "\nInteger:\n"
                    "Whole numbers without a decimal point.\n"
                    "Example:\n"
                    "x = 10\n"
                    "y = -5\n")
                
            elif num1 == '2':
                print(
                    "\nFloat:\n"
                    "Numbers with a decimal point.\n"
                    "Example:\n"
                    "x = 3.14\n"
                    "y = -0.5\n")
                
            elif num1 == '3':
                print(
                    "\nString:\n"
                    "Sequence of characters, enclosed in single or double quotes.\n"
                    "Example:\n"
                    "name = 'Sandra'\n"
                    "greeting = \"Hello, World!\"\n")
                
            elif num1 == '4':
                print(
                    "\nBoolean:\n"
                    "Represents True or False values.\n"
                    "Example:\n"
                    "is_active = True\n"
                    "has_passed = False\n")
                
            elif num1 == '5':
                print(
                    "\nType Conversion:\n"
                    "Converting one data type to another using functions like int(), float(), str(), bool().\n"
                    "Examples:\n"
                    "x = int(3.5)      # converts float to integer, x = 3\n"
                    "y = float(10)     # converts integer to float, y = 10.0\n"
                    "name = str(100)   # converts integer to string, name = '100'\n"
                    "flag = bool(1)    # converts integer to boolean, flag = True\n")
                
            elif num1 == '6':  
                break  # Back to main menu
            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 4: STRINGS
    elif num == '4':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nSTRINGS SUBTOPICS"
            "\n1. What Strings Are"
            "\n2. Accessing Characters"
            "\n3. String Length"
            "\n4. Concatenation"
            "\n5. Repetition"
            "\n6. Escape Characters"
            "\n7. String Methods"
            "\n8. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat Strings Are:\n"
                "Strings are sequences of characters enclosed in single (' ') or double (\" \") quotes.\n"
                "Example:\n"
                "message = \"Hello\"\n")

            elif num1 == '2':
                print(
                "\nAccessing Characters:\n"
                "Each character in a string has an index starting from 0.\n"
                "Example:\n"
                "text = \"HELLO\"\n"
                "text[0] → H\n"
                "text[1] → E\n")

            elif num1 == '3':
                print(
                "\nString Length:\n"
                "Tells how many characters are in a string.\n"
                "Example:\n"
                "len(\"Apple\") → 5\n")

            elif num1 == '4':
                print(
                "\nConcatenation:\n"
                "Joining two or more strings together using +.\n"
                "Example:\n"
                "\"Hello\" + \"World\" → \"HelloWorld\"\n")

            elif num1 == '5':
                print(
                "\nRepetition:\n"
                "Repeating a string multiple times using *.\n"
                "Example:\n"
                "\"Hi\" * 3 → \"HiHiHi\"\n")

            elif num1 == '6':
                print(
                "\nEscape Characters:\n"
                "Special characters used inside strings.\n"
                "Example:\n"
                "She said \"Hello\" → She said \"Hello\"\n")

            elif num1 == '7':
                print(
                "\nString Methods:\n"
                "Common functions used to modify strings.\n"
                "Examples:\n"
                "\"hello\".upper() → \"HELLO\"\n"
                "\"HELLO\".lower() → \"hello\"\n"
                "\"  hi  \".strip() → \"hi\"\n"
                "\"apple\".replace(\"a\", \"A\") → \"Apple\"\n")

            elif num1 == '8':
                break 

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 5: INPUT & OUTPUT
    elif num == '5':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nINPUT & OUTPUT SUBTOPICS"
            "\n1. What is Input?"
            "\n2. What is Output?"
            "\n3. Using input()"
            "\n4. Using print()"
            "\n5. Printing Multiple Values"
            "\n6. Formatting Output"
            "\n7. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat is Input?:\n"
                "Input refers to data entered by the user while the program is running.\n"
                "It uses the input() function.\n"
                "Example:\n"
                "name = input(\"Enter your name: \")\n")

            elif num1 == '2':
                print(
                "\nWhat is Output?:\n"
                "Output refers to the information displayed to the user.\n"
                "It uses the print() function.\n"
                "Example:\n"
                "print(\"Hello, world!\")\n")

            elif num1 == '3':
                print(
                "\nUsing input():\n"
                "input() reads user input as a string.\n"
                "Example:\n"
                "age = input(\"Enter age: \")\n"
                "print(\"Your age is\", age)\n")

            elif num1 == '4':
                print(
                "\nUsing print():\n"
                "print() displays values, text, or variables on the screen.\n"
                "Example:\n"
                "print(\"Python is fun!\")\n")

            elif num1 == '5':
                print(
                "\nPrinting Multiple Values:\n"
                "print() can show many values using commas.\n"
                "Example:\n"
                "name = \"Sandra\"\n"
                "age = 16\n"
                "print(\"Name:\", name, \"Age:\", age)\n")

            elif num1 == '6':
                print(
                "\nFormatting Output:\n"
                "Formatting makes output cleaner.\n"
                "Examples:\n"
                "name = \"Sandra\"\n"
                "print(f\"Hello {name}!\")   # f-string\n"
                "print(\"Hello {}\".format(name))   # format()\n"
)

            elif num1 == '7':
                break 

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 6: OPERATORS
    elif num == '6':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nOPERATORS SUBTOPICS"
            "\n1. Arithmetic Operators"
            "\n2. Comparison Operators"
            "\n3. Logical Operators"
            "\n4. Assignment Operators"
            "\n5. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nArithmetic Operators:\n"
                "Used for basic mathematical operations.\n"
                "Examples:\n"
                "x = 10\n"
                "y = 3\n"
                "print(x + y)   # Addition\n"
                "print(x - y)   # Subtraction\n"
                "print(x * y)   # Multiplication\n"
                "print(x / y)   # Division\n"
                "print(x % y)   # Modulus (remainder)\n"
                "print(x ** y)  # Exponent\n"
                "print(x // y)  # Floor division\n")

            elif num1 == '2':
                print(
                "\nComparison Operators:\n"
                "Used to compare values; results are True or False.\n"
                "Examples:\n"
                "x = 5\n"
                "y = 10\n"
                "print(x == y)  # Equal to\n"
                "print(x != y)  # Not equal to\n"
                "print(x > y)   # Greater than\n"
                "print(x < y)   # Less than\n"
                "print(x >= y)  # Greater than or equal to\n"
                "print(x <= y)  # Less than or equal to\n")

            elif num1 == '3':
                print(
                "\nLogical Operators:\n"
                "Used to combine multiple conditions.\n"
                "Examples:\n"
                "x = 5\n"
                "y = 10\n"
                "print(x < 10 and y > 5)   # and\n"
                "print(x < 3 or y == 10)   # or\n"
                "print(not(x == 5))        # not\n")

            elif num1 == '4':
                print(
                "\nAssignment Operators:\n"
                "Used to assign values to variables.\n"
                "Examples:\n"
                "x = 10    # assign\n"
                "x += 5    # x = x + 5\n"
                "x -= 3    # x = x - 3\n"
                "x *= 2    # x = x * 2\n"
                "x /= 4    # x = x / 4\n"
                "x %= 3    # x = x % 3\n"
                "x **= 2   # x = x ** 2\n")

            elif num1 == '5':
                break

            else:
             print("\nInvalid choice. Please try again.")

# CATEGORY 7: IF STATEMENTS
    elif num == '7':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nIF STATEMENTS SUBTOPICS"
            "\n1. Basic if statement"
            "\n2. if-else statement"
            "\n3. if-elif-else statement"
            "\n4. Nested if"
            "\n5. Go Back to Main Menu"
            )

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nBasic if Statement:\n"
                "Runs code only when a condition is True.\n"
                "Example:\n"
                "age = 18\n"
                "if age >= 18:\n"
                "    print('You are an adult.')\n")

            elif num1 == '2':
                print(
                "\nif-else Statement:\n"
                "Chooses between two blocks of code.\n"
                "Example:\n"
                "age = 16\n"
                "if age >= 18:\n"
                "    print('Adult')\n"
                "else:\n"
                "    print('Minor')\n")

            elif num1 == '3':
                print(
                "\nif-elif-else Statement:\n"
                "Used when there are multiple conditions.\n"
                "Example:\n"
                "grade = 85\n"
                "if grade >= 90:\n"
                "    print('A')\n"
                "elif grade >= 80:\n"
                "    print('B')\n"
                "elif grade >= 70:\n"
                "    print('C')\n"
                "else:\n"
                "    print('F')\n")

            elif num1 == '4':
                print(
                "\nNested if:\n"
                "An if statement inside another if.\n"
                "Example:\n"
                "age = 20\n"
                "has_id = True\n"
                "\n"
                "if age >= 18:\n"
                "    if has_id:\n"
                "        print('Entry allowed')\n"
                "    else:\n"
                "        print('ID required')\n"
                "else:\n"
                "    print('Too young')\n")

            elif num1 == '5':
                break  

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 8: LOOPS
    elif num == '8':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nLOOPS SUBTOPICS"
            "\n1. while loop"
            "\n2. for loop"
            "\n3. break statement"
            "\n4. continue statement"
            "\n5. Nested loops"
            "\n6. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nwhile Loop:\n"
                "Repeats a block of code while a condition is True.\n"
                "Example:\n"
                "count = 1\n"
                "while count <= 5:\n"
                "    print(count)\n"
                "    count += 1\n")

            elif num1 == '2':
                print(
                "\nfor Loop:\n"
                "Used to iterate over a sequence (list, string, range, etc.).\n"
                "Example:\n"
                "for x in range(5):\n"
                "    print(x)\n")

            elif num1 == '3':
                print(
                "\nbreak Statement:\n"
                "Stops the loop immediately.\n"
                "Example:\n"
                "for i in range(10):\n"
                "    if i == 5:\n"
                "        break\n"
                "    print(i)\n")

            elif num1 == '4':
                print(
                "\ncontinue Statement:\n"
                "Skips the current loop iteration and continues.\n"
                "Example:\n"
                "for i in range(5):\n"
                "    if i == 2:\n"
                "        continue\n"
                "    print(i)\n")

            elif num1 == '5':
                print(
                "\nNested Loops:\n"
                "A loop inside another loop.\n"
                "Example:\n"
                "for i in range(3):\n"
                "    for j in range(2):\n"
                "        print(i, j)\n")

            elif num1 == '6':
                break  

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 9: LISTS
    elif num == '9':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nLISTS SUBTOPICS"
            "\n1. What lists are"
            "\n2. Accessing items"
            "\n3. Adding items"
            "\n4. Removing items"
            "\n5. List methods"
            "\n6. Slicing"
            "\n7. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat Lists Are:\n"
                "Lists store multiple items in a single variable.\n"
                "They are ordered, changeable, and allow duplicates.\n"
                "Example:\n"
                "fruits = ['apple', 'banana', 'orange']\n")

            elif num1 == '2':
                print(
                "\nAccessing Items:\n"
                "Use index numbers (starting at 0).\n"
                "Example:\n"
                "fruits = ['apple', 'banana', 'orange']\n"
                "print(fruits[0])  # apple\n"
                "print(fruits[-1]) # orange\n")

            elif num1 == '3':
                print(
                "\nAdding Items:\n"
                "Use append() to add at the end, insert() to add at a specific position.\n"
                "Example:\n"
                "fruits = ['apple', 'banana']\n"
                "fruits.append('orange')\n"
                "fruits.insert(1, 'mango')\n")

            elif num1 == '4':
                print(
                "\nRemoving Items:\n"
                "Use remove(), pop(), or del.\n"
                "Example:\n"
                "fruits = ['apple', 'banana', 'orange']\n"
                "fruits.remove('banana')\n"
                "fruits.pop(0)\n"
                "del fruits[1]\n")

            elif num1 == '5':
                print(
                "\nCommon List Methods:\n"
                "append() - adds item\n"
                "insert() - inserts item\n"
                "remove() - removes item\n"
                "pop() - removes by index\n"
                "sort() - sorts list\n"
                "reverse() - reverses list\n"
                "clear() - empties the list\n")

            elif num1 == '6':
                print(
                "\nList Slicing:\n"
                "Used to get parts of a list.\n"
                "Example:\n"
                "fruits = ['a', 'b', 'c', 'd', 'e']\n"
                "print(fruits[1:4])   # ['b', 'c', 'd']\n"
                "print(fruits[:3])    # ['a', 'b', 'c']\n"
                "print(fruits[2:])    # ['c', 'd', 'e']\n")

            elif num1 == '7':
                break  # Back to main menu

            else:
                print("\nInvalid choice. Please try again.")
       
# CATEGORY 10: DICTIONARIES
    elif num == '10':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nDICTIONARIES SUBTOPICS"
            "\n1. What dictionaries are"
            "\n2. Accessing values"
            "\n3. Adding & updating items"
            "\n4. Removing items"
            "\n5. Dictionary methods"
            "\n6. Looping through dictionaries"
            "\n7. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat Dictionaries Are:\n"
                "Dictionaries store data in key-value pairs.\n"
                "They are unordered, changeable, and do not allow duplicate keys.\n"
                "Example:\n"
                "student = {\n"
                "    'name': 'Sandra',\n"
                "    'age': 18,\n"
                "    'grade': '12'\n"
                "}\n")

            elif num1 == '2':
                print(
                "\nAccessing Values:\n"
                "Use the key name inside square brackets or the get() method.\n"
                "Example:\n"
                "student = {'name': 'Ana', 'age': 17}\n"
                "print(student['name'])      # Ana\n"
                "print(student.get('age'))   # 17\n")

            elif num1 == '3':
                print(
                "\nAdding & Updating Items:\n"
                "Simply assign a value to a key.\n"
                "Example:\n"
                "student = {'name': 'Mia'}\n"
                "student['age'] = 16         # Add\n"
                "student['name'] = 'Maria'   # Update\n")

            elif num1 == '4':
                print(
                "\nRemoving Items:\n"
                "Use pop(), popitem(), del, or clear().\n"
                "Example:\n"
                "student = {'name': 'Ana', 'age': 17}\n"
                "student.pop('age')        # removes 'age'\n"
                "student.popitem()         # removes last inserted item\n"
                "del student['name']       # deletes a key\n"
                "student.clear()           # empties dictionary\n")

            elif num1 == '5':
                print(
                "\nCommon Dictionary Methods:\n"
                "keys()   - returns all keys\n"
                "values() - returns all values\n"
                "items()  - returns key-value pairs\n"
                "update() - updates dictionary\n"
                "clear()  - removes all items\n")

            elif num1 == '6':
                print(
                "\nLooping Through Dictionaries:\n"
                "Use a for loop to get keys, values, or both.\n"
                "Example:\n"
                "student = {'name': 'Ana', 'age': 17}\n"
                "for key in student:\n"
                "    print(key)            # prints keys\n\n"
                "for value in student.values():\n"
                "    print(value)          # prints values\n\n"
                "for key, value in student.items():\n"
                "    print(key, value)     # prints both\n")

            elif num1 == '7':
                break  

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 11: FUNCTIONS
    elif num == '11':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nFUNCTIONS SUBTOPICS"
            "\n1. What functions are"
            "\n2. Creating a function"
            "\n3. Calling a function"
            "\n4. Parameters and arguments"
            "\n5. Return statement"
            "\n6. Default parameters"
            "\n7. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat Functions Are:\n"
                "Functions are reusable blocks of code that perform a specific task.\n"
                "They help make programs organized and avoid repeating code.\n"
                "Example:\n"
                "def greet():\n"
                "    print('Hello!')\n")

            elif num1 == '2':
                print(
                "\nCreating a Function:\n"
                "Use the 'def' keyword followed by a name and parentheses.\n"
                "Example:\n"
                "def say_hello():\n"
                "    print('Hello, World!')\n")

            elif num1 == '3':
                print(
                "\nCalling a Function:\n"
                "Call the function by using its name followed by parentheses.\n"
                "Example:\n"
                "def greet():\n"
                "    print('Hi!')\n"
                "\n"
                "greet()   # calls the function\n")

            elif num1 == '4':
                print(
                "\nParameters and Arguments:\n"
                "Parameters are variables inside the function.\n"
                "Arguments are the actual values passed when calling the function.\n"
                "Example:\n"
                "def greet(name):\n"
                "    print('Hello,', name)\n"
                "\n"
                "greet('Sandra')   # 'Sandra' is the argument\n")

            elif num1 == '5':
                print(
                "\nReturn Statement:\n"
                "A function can return a value using 'return'.\n"
                "Example:\n"
                "def add(a, b):\n"
                "    return a + b\n"
                "\n"
                "result = add(3, 4)   # result is 7\n")

            elif num1 == '6':
                print(
                "\nDefault Parameters:\n"
                "You can give a default value to a parameter.\n"
                "If no argument is provided, the default is used.\n"
                "Example:\n"
                "def greet(name='Student'):\n"
                "    print('Hello,', name)\n"
                "\n"
                "greet()           # uses default\n"
                "greet('Mia')      # uses provided argument\n")

            elif num1 == '7':
                break  # Back to main menu

            else:
                print("\nInvalid choice. Please try again.")

 # CATEGORY 12: MODULES
    elif num == '12':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nMODULES SUBTOPICS"
            "\n1. What modules are"
            "\n2. Importing a module"
            "\n3. Using module functions"
            "\n4. Importing specific parts"
            "\n5. Creating your own module"
            "\n6. Module alias"
            "\n7. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat Modules Are:\n"
                "Modules are separate Python files containing code like functions, variables, or classes.\n"
                "They help organize programs and allow code reuse.\n"
                "Example: a file 'mytools.py' with reusable functions.\n")

            elif num1 == '2':
                print(
                "\nImporting a Module:\n"
                "Use the 'import' keyword to use a module.\n"
                "Example:\n"
                "import math\n"
                "print(math.sqrt(25))  # 5.0\n")

            elif num1 == '3':
                print(
                "\nUsing Module Functions:\n"
                "Access functions from a module using module_name.function_name.\n"
                "Example:\n"
                "import random\n"
                "print(random.randint(1, 10))  # random number between 1 and 10\n")

            elif num1 == '4':
                print(
                "\nImporting Specific Parts:\n"
                "Import only what you need using 'from module import'.\n"
                "Example:\n"
                "from math import sqrt\n"
                "print(sqrt(16))  # 4.0\n")

            elif num1 == '5':
                print(
                "\nCreating Your Own Module:\n"
                "1. Make a Python file, e.g., mytools.py\n"
                "2. Add code (functions, variables, etc.)\n"
                "3. Import it in another file:\n"
                "import mytools\n"
                "mytools.greet()  # calls function in module\n")

            elif num1 == '6':
                print(
                "\nModule Alias:\n"
                "Rename a module for convenience using 'as'.\n"
                "Example:\n"
                "import pandas as pd\n"
                "df = pd.DataFrame(data)\n")

            elif num1 == '7':
                break 

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 13: FILE HANDLING
    elif num == '13':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nFILE HANDLING SUBTOPICS"
            "\n1. What file handling is"
            "\n2. Opening files"
            "\n3. Reading files"
            "\n4. Writing files"
            "\n5. Closing files"
            "\n6. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat File Handling Is:\n"
                "File handling refers to working with files on your computer.\n"
                "You can read, write, and manipulate files using Python.\n")

            elif num1 == '2':
                print(
                "\nOpening Files:\n"
                "Use the 'open()' function with the file name and mode.\n"
                "Modes: 'r' = read, 'w' = write, 'a' = append, 'rb'/'wb' = binary\n"
                "Example:\n"
                "file = open('example.txt', 'r')\n")

            elif num1 == '3':
                print(
                "\nReading Files:\n"
                "Read file content using methods like read(), readline(), or readlines().\n"
                "Example:\n"
                "file = open('example.txt', 'r')\n"
                "content = file.read()\n"
                "print(content)\n")

            elif num1 == '4':
                print(
                "\nWriting Files:\n"
                "Write or append to a file using 'w' or 'a' mode.\n"
                "Example:\n"
                "file = open('example.txt', 'w')\n"
                "file.write('Hello, World!')\n")

            elif num1 == '5':
                print(
                "\nClosing Files:\n"
                "Always close a file after opening it using 'close()' to free resources.\n"
                "Example:\n"
                "file = open('example.txt', 'r')\n"
                "file.close()\n")

            elif num1 == '6':
                break  

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 14: ERRORS
    elif num == '14':
        os.system('cls')
        while True:  # Subtopics
            print(
            "\nERRORS SUBTOPICS"
            "\n1. What errors are"
            "\n2. Syntax errors"
            "\n3. Runtime errors"
            "\n4. Logical errors"
            "\n5. Exception handling"
            "\n6. Go Back to Main Menu")

            num1 = input("Choose what would you like to learn ------> ")
            os.system('cls')

            if num1 == '1':
                print(
                "\nWhat Errors Are:\n"
                "Errors occur when a program cannot run as expected.\n"
                "They can be due to mistakes in code, incorrect input, or unexpected situations.\n")

            elif num1 == '2':
                print(
                "\nSyntax Errors:\n"
                "Errors caused by incorrect Python syntax.\n"
                "Example:\n"
                "print('Hello'   # missing closing parenthesis\n")

            elif num1 == '3':
                print(
                "\nRuntime Errors:\n"
                "Errors that occur while the program is running.\n"
                "Example:\n"
                "x = 10 / 0  # division by zero\n")

            elif num1 == '4':
                print(
                "\nLogical Errors:\n"
                "Errors in logic where the program runs but produces incorrect results.\n"
                "Example:\n"
                "x = 5\n"
                "y = 2\n"
                "sum = x - y  # should be x + y\n")

            elif num1 == '5':
                print(
                "\nException Handling:\n"
                "Use try-except blocks to handle errors gracefully.\n"
                "Example:\n"
                "try:\n"
                "    x = 10 / 0\n"
                "except ZeroDivisionError:\n"
                "    print('Cannot divide by zero')\n")

            elif num1 == '6':
                break  

            else:
                print("\nInvalid choice. Please try again.")

# CATEGORY 15: QUIZ TIME
    elif num == '15':
        import random

        print("\n🎉 QUIZ TIME! Answer the questions with a, b, or c. Let's see how well you know Python!")

    # Questions
        qs = [{"question": "What is the output of: print(2 + 3)?",
            "options": {"a": "23", "b": "5", "c": "Error"},
            "answer": "b"},
        {"question": "Which keyword is used to define a function?",
            "options": {"a": "func", "b": "define", "c": "def"},
            "answer": "c"},
        {"question": "What data type is True or False?",
            "options": {"a": "Boolean", "b": "String", "c": "Integer"},
            "answer": "a"},
        {"question": "Which operator is used for multiplication?",
            "options": {"a": "*", "b": "x", "c": "%"},
            "answer": "a"},
        {"question": "How do you start a comment in Python?",
            "options": {"a": "//", "b": "#", "c": "/*"},
            "answer": "b"},
        {"question": "Correct file extension for Python files?",
            "options": {"a": ".py", "b": ".python", "c": ".txt"},
            "answer": "a"},
        {"question": "Which of these is a list?",
            "options": {"a": "{1,2,3}", "b": "[1,2,3]", "c": "(1,2,3)"},
            "answer": "b"},
        {"question": "Function to display output?",
            "options": {"a": "echo()", "b": "print()", "c": "display()"},
            "answer": "b"},
        {"question": "What will type(3.14) return?",
            "options": {"a": "int", "b": "float", "c": "str"},
            "answer": "b"},
        {"question": "Keyword to handle exceptions?",
            "options": {"a": "try-except", "b": "catch", "c": "error"},
            "answer": "a"},
        {"question": "Which symbol is used for floor division?",
            "options": {"a": "/", "b": "//", "c": "%"},
            "answer": "b"},
        {"question": "How to create a string in Python?",
            "options": {"a": "'Hello'", "b": "[Hello]", "c": "{Hello}"},
            "answer": "a"},
        {"question": "What does len() do?",
            "options": {"a": "Prints value", "b": "Calculates length", "c": "Creates variable"},
            "answer": "b"},
        {"question": "Which is a correct variable name?",
            "options": {"a": "2name", "b": "_name", "c": "my-name"},
            "answer": "b"},]
        
        
        
        while True:
            # Random 10 questions
            questions = random.sample(qs, 10)
            score = 0
            

            for q in questions:
                print(f"\n{q['question']}")
                for key in ['a', 'b', 'c']:
                    print(f"  {key}. {q['options'][key]}")

                ans = input("Your answer (a/b/c): ").lower()
                if ans == q["answer"]:
                    print("✅ Correct! Awesome job! 😎")
                    score += 1
                else:
                    correct_val = q["options"][q["answer"]]
                    print(f"❌ Oops! The correct answer is: {correct_val} 😢")

            print(f"\n🎉 Quiz finished! Your total score: {score} / 10")

            replay = input("\nDo you want to try another quiz? (y/n): ").lower()
            if replay == 'y':
                print("\n🔄 Shuffling new quiz...")
                continue
            else:
                print("\nReturning to main menu...")
                break

# CATEGORY 16: TRY CODING
    elif num == '16':  
        while True:
            print("\n💻 Try Your Python Code Here!")
            print("(Press ENTER on an empty line to run your code)\n")

            lines = []
            while True:
                line = input("")
                if line == "":
                    break
                lines.append(line)

            user_code = "\n".join(lines)

            os.system('cls')

            try:
                exec(user_code)
            except Exception as e:
                print(f"⚠️ Error: {e}")

            choice = input("\nWant to try again? (y/n): ").lower()

            if choice == "n":
                os.system('cls')
                break
            else:
                os.system('cls')

           
