# functions in Python

# function 1
def Hello():
    print("Hello, World!")

Hello()  # Calling the function to print Hello, World!

# function 2
def sum(num1, num2):
    return num1 + num2

result = sum(5, 10)
print("Sum is:", result)

# function 3
def do_nothing():
    pass  # Function that does nothing

print("Calling do_nothing function...")
do_nothing()  # Calling the do_nothing function

# function 4
def sum(num1, num2):
    if type(num1) is not int or type(num2) is not int:
        return "Both arguments must be integers."
    return num1 + num2

print("Sum of 5 and 10 is:", sum(5, 10))
print("Sum of 5 and '10' is:", sum(5, '10'))

# function 5
def muliple_items(*args):
    print(args)
    print(type(args))

muliple_items(1, 2, 3, 4, 5)
muliple_items('a', 'b', 'c')

# function 6
def add(*nums):
    sum = 0
    for num in nums:
        sum += num
    return sum

print("Sum of 1, 2, 3 is:", add(1, 2, 3))

# function 7
def keyword_arguments(**kwargs):
    print(kwargs)
    print(type(kwargs))

keyword_arguments(name="Alice", age=30, city="New York")
keyword_arguments(a=1, b=2, c=3, d=4)

# function 8
def display_info(a, b, *args, option=False, **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("option:", option)
    print("kwargs:", kwargs)

display_info(1, 2, 3, 4, 5, option=True, name="Bob", age=25)