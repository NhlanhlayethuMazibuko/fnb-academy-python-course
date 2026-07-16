# Multi-Function Calculator

# Collect two numbers from user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# if the second number is 0, display a friendly error message instead of crashing
if num2 == 0:
    print("Sorry! You cannot divide by zero.")
else:

# Calculate and display: addition, subtraction, multiplication, division
    addition = round(num1 + num2, 2)
    subtraction = round(num1 - num2, 2)
    multiplication = round(num1 * num2, 2)
    division = round(num1 / num2, 2)

# Calculate and display: floor division and modulus
    floor_division = round(num1 // num2, 2)
    modulus = round(num1 % num2, 2)

# Display results
    print("\n-------------------------------")
    print(f"{'Operation'}{' Result'}")
    print("-------------------------------")
    print(f"{'Addition:'} {addition}")
    print(f"{'Subtraction:'} {subtraction}")
    print(f"{'Multiplication:'} {multiplication}")
    print(f"{'Division:'} {division}")
    print(f"{'Floor Division:'} {floor_division}")
    print(f"{'Modulus:'} {modulus}")
    print("-------------------------------")    