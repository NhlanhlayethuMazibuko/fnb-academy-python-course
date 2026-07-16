# Adding two numbers

#num1 = input("Enter the first number: ")
#num2 = input("Enter the second number: ")

#print(num1 + num2) 
# Returns concatenated string instead of sum

#print(float(num1) + float(num2))

            # Core data types
            # str : String
            # int : Whole number
            # float : Decimal number
            # bool : True or False

# Calculating the tip

bill = float(input("Enter the bill amount: R"))
tip = 0.15

val_tip = bill * tip
total_cost = val_tip + bill 

print(f"Here is the tip: {val_tip}")
print(f"Here is the tip: {round(val_tip, 2)} rounded")

print(f"Here is the total cost: {total_cost}")
print(f"Here is the total cost: {round(total_cost, 2)} rounded")