# Student Study and Internship Planner
# My first Python project

print("========================================")
print("   STUDENT STUDY & INTERNSHIP PLANNER")
print("========================================")

# Ask the user for their name
name = input("Enter your name: ")

# Welcome the user
print()
print("Welcome,", name)
print("Let's create your study plan!")
print()

# Ask the user to choose a university course
print("Choose your university course:")
print("1. Computer Science")
print("2. Software Engineering")
print("3. Cyber Security")
print("4. Artificial Intelligence")

course_choice = int(input("Enter your choice (1-4): "))

# Decide which course the user selected
if course_choice == 1:
    course = "Computer Science"

elif course_choice == 2:
    course = "Software Engineering"

elif course_choice == 3:
    course = "Cyber Security"

elif course_choice == 4:
    course = "Artificial Intelligence"

else:
    course = "Unknown Course"

# Display the selected course
print()
print("Your chosen course is:", course)

# Ask how many study tasks the user wants
number_of_tasks = int(input("How many study tasks do you want to add? "))

# Start the task counter
task_number = 1

# Repeat until all tasks have been entered
while task_number <= number_of_tasks:

    task = input("Enter study task " + str(task_number) + ": ")

    print("Task added:", task)

    task_number = task_number + 1

# Ask the user about internship preparation
print()
print("Internship Preparation")
print("----------------------")

print("1. Learn Python")
print("2. Build GitHub projects")
print("3. Practise coding problems")
print("4. Prepare for technical interviews")

internship_choice = int(input("Choose your internship goal (1-4): "))

# Decide which internship goal was selected
if internship_choice == 1:
    internship_goal = "Learn Python"

elif internship_choice == 2:
    internship_goal = "Build GitHub projects"

elif internship_choice == 3:
    internship_goal = "Practise coding problems"

elif internship_choice == 4:
    internship_goal = "Prepare for technical interviews"

else:
    internship_goal = "No valid goal selected"

# Display the final plan
print()
print("========================================")
print("             YOUR PLAN")
print("========================================")

print("Name:", name)
print("Course:", course)
print("Internship Goal:", internship_goal)

print()
print("Good luck with your studies!")
print("Keep learning and building projects!")
