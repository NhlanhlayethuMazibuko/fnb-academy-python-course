# Student grade classifier

# Collect information
name = input("What is your name? ")
mark1 = float(input("Mark 1: "))
mark2 = float(input("Mark 2: "))
mark3 = float(input("Mark 3: "))

# Calculate the average
average = (mark1 + mark2 + mark3) / 3

# Assign a grade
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

# Assign pass or fail
if average >= 50:
    status = "Pass"
else:
    status = "Fail"

# Show results
print("\n--- Report Card ---")
print(f"Name: {name}")
print(f"Mark 1: {mark1}")
print(f"Mark 2: {mark2}")
print(f"Mark 3: {mark3}")
print(f"Average: {round(average,2)}")
print(f"Grade obtained: {grade}")
print(f"Status: {status}")

# Flag marks
if mark1 < 40:
    print("Needs intervention!")

if mark2 < 40:
    print("Needs intervention!")

if mark3 < 40:
    print("Needs intervention!")