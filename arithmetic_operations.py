# Week 4 Lab 2
# Performs basic arithmetic operations on two numbers chosen by the user

# Get two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Display the menu of operations
print("\nChoose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Power")
print("6. Average")

# Get the user's choice
choice = input("Enter your choice (1-6): ")

# Perform the chosen operation and display the result
if choice == "1":
    result = num1 + num2
    print(f"\n{num1} + {num2} = {result:.2f}")
elif choice == "2":
    result = num1 - num2
    print(f"\n{num1} - {num2} = {result:.2f}")
elif choice == "3":
    result = num1 * num2
    print(f"\n{num1} * {num2} = {result:.2f}")
elif choice == "4":
    result = num1 / num2
    print(f"\n{num1} / {num2} = {result:.2f}")
elif choice == "5":
    result = num1 ** num2
    print(f"\n{num1} ^ {num2} = {result:.2f}")
elif choice == "6":
    result = (num1 + num2) / 2
    print(f"\nThe average of {num1} and {num2} is {result:.2f}")
else:
    # Handle a choice that isn't 1-6
    print("\nInvalid choice. Please enter a number from 1 to 6.")