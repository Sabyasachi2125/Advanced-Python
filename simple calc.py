#Create a simple calculator that performs addition, subtraction, multiplication, and division based on user choice.(without functions)
#!/usr/bin/env python3
print("Simple Calculator")
print("Select operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = input("Enter choice (1/2/3/4): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if choice == '1':
    print(str(num1) + " + " + str(num2) + " = " + str(num1 + num2))
elif choice == '2':
    print(str(num1) + " - " + str(num2) + " = " + str(num1 - num2))
elif choice == '3':
    print(str(num1) + " * " + str(num2) + " = " + str(num1 * num2))
elif choice == '4':
    if num2 != 0:
        print(str(num1) + " / " + str(num2) + " = " + str(num1 / num2))
    else:
        print("Error! Division by zero.")