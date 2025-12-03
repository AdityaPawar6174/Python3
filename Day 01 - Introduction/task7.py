# make a mini Calculator, Get input for 2 variables a and b.
# Get input from user whether to add/sub/mul/div
# if user selects add then two numbers and so on
# PRINT results

a = int(input("Enter a: "))
b = int(input("Enter b: "))

opn = input("Enter operation (add/sub/mul/div): ")

if opn == "add":
    print("Addition:", a + b)

elif opn == "sub":
    print("Subtraction:", a - b)

elif opn == "mul":
    print("Multiplication:", a * b)

elif opn == "div":
    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero!")

else:
    print("Invalid Operation")
