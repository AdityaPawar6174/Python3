# json in python3

import json

x = {"name": "John", "age": 30, "city": "New York"}
print(type(x)) # dict

# convert python object to json string
print("------Converting Python object to JSON string------")

# convert dict to json string
y = json.dumps(x)
print(type(y)) # str
print(y)

print(json.dumps(["apple", "banana"])) # convert list to json string
print(json.dumps(("apple", "banana"))) # convert tuple to json string
print(json.dumps("hello")) # convert string to json string
print(json.dumps(42)) # convert int to json string
print(json.dumps(31.76)) # convert float to json string
print(json.dumps(True)) # convert true to json string
print(json.dumps(False)) # convert false to json string
print(json.dumps(None)) # convert null to json string
print(' ')