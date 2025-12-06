# For loop

print("-----Iterating over a String-----")
for i in "apple":
    print(i)

print("\n-----Using range()-----")
for i in range(5):
    print(i)

print("\n-----Using range() with start and end-----")
for i in range(2, 7):
    print(i)

print("\n-----Using range() with step-----")
for i in range(2, 20, 2):
    print(i)

# Nested for loop
print("\n-----Print Pattern-----")
for i in range(1, 3):
    print("Week: ", i)
    for j in range(1, 4):
        print("\tDay: ", j)


# Practice problems

# 1. print numbers between 2 numbers given by the user
print("\n-----Print numbers between two numbers-----")
# a = int(input("Enter the a value: "))
# b = int(input("Enter the b value: "))

# if a > b:
#     a, b = b, a

# for i in range(a, b + 1):
#     print(i)

# 2. Print Even numbers between 1 to 10
print("\n-----Print Even numbers between 1 to 10-----")
for i in range(1, 11):
    if i % 2 == 0:
        print(i)    
    
# 3. Count Odd numbers between 1 to 10
print("\n-----Count Odd numbers between 1 to 10-----")
count = 0
for i in range(1, 11):
    if i % 2 != 0:
        count += 1
print("Count of odd numbers:", count)

# 4. count the number which are divisible by 3 and 5 ...range(1 to 100)
print("\n-----Count numbers divisible by 3 and 5 between 1 to 100-----")
count = 0
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        count += 1
print("Count of numbers divisible by 3 and 5:", count)

# 5. Compute the sum of first 5 natural numbers
print("\n-----Sum of first 5 natural numbers-----")
total = 0
for i in range(1, 6):
    total += i
print("Sum of first 5 natural numbers:", total)

# 6. write a program to read 10 numbers from the user and find their sum and average
print("\n-----Sum and Average of 10 numbers-----")
# total = 0
# n = 10
# for i in range(n):
#     num = float(input(f"Enter number {i+1}: "))
#     total += num
# average = total / n
# print("Sum of 10 numbers:", total)
# print("Average of 10 numbers:", average)


# 7. Print pattern 
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()