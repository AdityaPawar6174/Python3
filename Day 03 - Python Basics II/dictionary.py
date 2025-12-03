# Dictionary --> Mutable unordered collection of key-value pairs
# {}

# Creating a dictionary
my_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(my_dict)
print(type(my_dict))

car = dict(brand="Toyota", model="Camry", year=2020)
print(car)
print(type(car))

# Dictionary methods
print('\n-----Dictionary methods-----')
print(my_dict.keys())    
print(my_dict.values())  
print(my_dict.items()) 

# Accessing values
print('\n-----Accessing values in the dictionary-----')
print(my_dict["name"])
print(my_dict.get("age"))  
print(my_dict.get("country", "USA"))  

# verify the existence of a key
print('\n-----Verifying the existence of a key in the dictionary-----')
print("name" in my_dict)  
print("address" in my_dict)  

# Adding the values
print('\n-----Adding or updating key-value pairs in the dictionary-----')
my_dict["age"] = 31  
my_dict["country"] = "USA"  
print(my_dict)

# updating the values 
print('\n-----Updating the values in the Car dictionary-----')
car["brand"] = "Honda"
car.update({"model": "Civic", "year": 2021})
print(car)

# Removing key-value pairs
print('\n-----Removing key-value pairs from the dictionary-----')
del my_dict["city"] # del keyword
print(my_dict)
removed_value = my_dict.pop("country") # pop method
print(removed_value)  
print(my_dict)

# creating a copy of the dictionary
print('\n-----Creating a copy of the dictionary-----')
car2 = car # bad way (reference copy)
print('bad copy')
print(car2)

car3 = car.copy() # good way (shallow copy)
print('\ngood copy')
print(car3)

car4 = dict(car) # another way (shallow copy)
print('\nanother way of copy')
print(car4)

# Nested dictionaries
print('\n-----Nested dictionaries-----')
employee = {
    "id": 101,
    "name": "Bob",
    "age": 28,
    "address": {
        "street": "123 Main St",
        "city": "Los Angeles",
        "state": "CA"
    },
    "skills": ["Python", "JavaScript", "SQL"]
}
print('\nEmployee 1:')
print(employee)

employee2 = {
    "id": 102,
    "name": "Carol",
    "age": 32,
    "address": {
        "street": "456 Elm St",
        "city": "Chicago",
        "state": "IL"
    },
    "skills": ["Java", "C#", "HTML"]
}
print('\nEmployee 2:')
print(employee2)

company = {
    "employees": [employee, employee2],
    "company_name": "Tech Solutions",
    "location": "Silicon Valley"
}
print('\nCompany:')
print(company)

print('\nAccessing nested dictionary values:')
print(company["employees"][0]["name"])
print(company["employees"][1]["address"]["city"])

