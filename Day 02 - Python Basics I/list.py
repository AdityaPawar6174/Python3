# List Data Type

fruits = ["apple", "banana", "cherry"]
print(type(fruits))
print(fruits)

data = [1, "hello", 3.14, True]
print(type(data))
print(data)
print(data[0])
print(data[-1])

print(fruits.index("banana"))
print(fruits[0:2])
print(fruits[0:])
print(fruits[1:])
print(fruits[-3:-1])
print(len(fruits))

# List Methods

fruits.append("orange") # append method to add an item
print(fruits)
fruits += ["grape", "kiwi"] # another way to add 
print(fruits)
fruits.extend(["mango", "pineapple"]) # extend method to 
print(fruits)

fruits.insert(1, "blueberry") # insert method to add at specific index
print(fruits)

fruits.remove("cherry") # remove method to remove an item
print(fruits)

popped_fruit = fruits.pop() # pop method to remove last item
print(popped_fruit)
print(fruits)

del fruits[0] # del statement to delete an item at specific index
print(fruits)

fruits.clear() # clear method to remove all items
print(fruits)

