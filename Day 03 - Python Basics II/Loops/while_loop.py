# While loop

while True:
    stuff = input("String to Capitalize (type q to quit): ")
    if stuff.lower() == 'q':
        break
    print(stuff.capitalize())
print("Exited the loop...")


while True:
    value = input("Enter a number to square (type q to quit): ")
    if value.lower() == 'q':
        break
    number = int(value)
    if number % 2 == 0:
        continue
    print("Square of", number, "is", number ** 2)


numbers = [1, 2, 3, 6, 7, 9]
index = 0
while index < len(numbers):
    number = numbers[index]
    if number % 2 == 0:
        print("Even number found:", number)
        break
    index += 1
else:
    print("No even number found in the list.")


# Practice problems
# 1. write loop statement to print following series 10,20,30,40,50,60,...200
print("\n-----Print series 10,20,30,...200-----")
num = 10
while num <= 200:
    print(num)
    num += 10
    
# 2. write a program to print first n natural numbers in reverse order
print("\n-----Print first n natural numbers in reverse order-----")
n = int(input("Enter the value of n: "))
while n >= 1:
    print(n)
    n -= 1 

# 3. write a program to find the factorial of a number
print("\n-----Factorial of a number-----")
num = int(input("Enter a number to find its factorial: "))
factorial = 1
temp = num
while temp > 1:
    factorial *= temp
    temp -= 1
print(f"Factorial of {num} is {factorial}")
