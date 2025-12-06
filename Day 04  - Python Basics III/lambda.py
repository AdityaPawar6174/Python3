# Lambda Functions
# A lambda function is a small anonymous function defined with the lambda keyword.

square = lambda x: x * x
print(square(5)) 

add_two = lambda num: num + 2
print(add_two(3))
print(add_two(8))

add = lambda a, b: a + b
print(add(4, 6))
print(add(10, 25))

# function that returns a lambda function
def function_builder(x):
    return lambda num: num + x

add_ten = function_builder(10)
add_twenty = function_builder(20)
print(add_ten(7))
print(add_twenty(7))

# using lambda with map()
numbers = [1, 2, 3, 4, 5]
squared_numbers = map(lambda num: num**2, numbers)
print(list(squared_numbers))

# using lambda with filter()
odd_numbers = filter(lambda num: num % 2 != 0, numbers)
print(list(odd_numbers))

# using lambda with reduce()
from functools import reduce
numbers = [1, 2, 3, 4, 5, 6, 7]
add_nums = reduce(lambda acc, curr: acc + curr, numbers)
print(add_nums)

print(sum(numbers))

names = ["Alice", "Bob", "Charlie", "David"]
char_count = reduce(lambda acc, name: acc + len(name), names, 0)
print(char_count)