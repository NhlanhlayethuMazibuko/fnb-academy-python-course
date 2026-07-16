# Student Report System

# Store students as a list of dictionaries
students = [
    {"name": "Nhlanhla", "maths": 85, "english": 76, "science": 91},
    {"name": "John", "maths": 65, "english": 72, "science": 68},
    {"name": "Sarah", "maths": 95, "english": 89, "science": 94},
    {"name": "Peter", "maths": 48, "english": 55, "science": 50},
    {"name": "Lerato", "maths": 30, "english": 40, "science": 38}
]

# Store processed results
results = []

# Variables for class statistics
total_average = 0
highest_average = 0
lowest_average = 100

# Process every student
for student in students:

    # Calculate average
    average = (
        student["maths"] +
        student["english"] +
        student["science"]
    ) / 3

    # Assign grade
    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    # Pass or Fail
    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"

    # Save the student's result
    results.append({
        "name": student["name"],
        "average": round(average, 2),
        "grade": grade,
        "status": status
    })

    # Update statistics
    total_average += average

    if average > highest_average:
        highest_average = average

    if average < lowest_average:
        lowest_average = average

# Calculate class average
class_average = total_average / len(students)

# Display report
print("--- CLASS REPORT ---")

for result in results:
    print(f"Name   : {result['name']}")
    print(f"Average: {result['average']}")
    print(f"Grade  : {result['grade']}")
    print(f"Status : {result['status']}")

print(f"Class Average : {round(class_average,2)}")
print(f"Highest Average: {round(highest_average,2)}")
print(f"Lowest Average : {round(lowest_average,2)}")

# Search section
while True:

    search = input("\nEnter a student name to search (or type 'exit'): ").strip()

    if search.lower() == "exit":
        print("Goodbye!")
        break

    found = False

    for result in results:

        if result["name"].lower() == search.lower():

            print("\nStudent Found")
            print(f"Name   : {result['name']}")
            print(f"Average: {result['average']}")
            print(f"Grade  : {result['grade']}")
            print(f"Status : {result['status']}")

            found = True
            break

    if found == False:
        print("Student not found.")