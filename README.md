# Yoga-Management-system
# Yoga-Management-system

1. Programming Language
The project is developed in Python, chosen for its simplicity and readability. Only core Python concepts like lists, loops, and functions are used, making the system lightweight and easy to run.
2. Data Storage
Member information (name, age, yoga type) is stored inside a Python list of dictionaries.
Each member is represented as a dictionary, e.g.
{"name": "Asha", "age": 25, "yoga_type": "Hatha Yoga"}
3. System Modules / Functions
To maintain clarity, the system is divided into small modules:

a. add_member()
Takes user input for member details.
Creates a dictionary and stores it in the main list.
b. view_members()
Displays all registered yoga members in a structured format.
c. search_member()
Searches for a member by name using a loop.
Shows the details if found.
d. delete_member()
Removes a member from the list based on the name provided.
e. main_menu()
Acts as the central navigation.
Continuously loops until the user chooses to exit.
Handles choices and directs the user to respective functions.


4. User Interaction

The system runs in the terminal/command prompt.
Input-based menu allows users to choose actions.
The interface is simple and beginner-friendly.


5. Execution Steps

1. Install Python.


2. Save the code in a file like yoga_system.py.


3. Run the program using:

python yoga_system.py


4. Use the menu to add, search, delete, or view members.


6. System Output
Clear print statements guide the user through every step.
All actions (add, delete, search) show confirmation messages.
