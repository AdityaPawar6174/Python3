# error --> Is a mistake in the code
# exception --> Is an event that occurs during the execution of a program that disrupts the normal flow of instructions.


# compile time error
print("---compile time error---")
print("Hi")
print("Hello")
# printt("hey") # NameError: name 'printt' is not defined

x = 20 
print(x) 
# print(y) # NameError: name 'y' is not defined


# run time error
print("\n---run time error---")
# print(10/0)  # ZeroDivisionError

a = int(input("Enter a: "))
b = int(input("Enter b: "))
print(a+b)  # if a or b is not an integer, it will raise ValueError
print(a/b)  # ZeroDivisionError if b is 0


# handling exceptions using try and except block
print("\n---handling exceptions ---")
try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(a/b)
except Exception as e:
    print("Error occurred:", e)

