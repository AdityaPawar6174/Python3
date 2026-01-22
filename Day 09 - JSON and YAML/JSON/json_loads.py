import json

people_string = """
{
    "people": [
        {
            "name": "Aditya",
            "phone": "1234567890",
            "emails": ["aditya@example.com", "aditya.work@example.com"],
            "has_license": true
        },
        {
            "name": "Ujjwal",
            "phone": "0987654321",
            "emails": null,
            "has_license": true
        },
        {
            "name": "Diksha",
            "phone": "4654354354",
            "emails": ["diksha@example.com", "diksha.work@example.com"],
            "has_license": false
        }
    ]
}
"""

# Parse JSON string to Python object
print("------Parsing JSON string to Python object------")
data = json.loads(people_string)
print(data)
print(type(data))

print(type(data['people']))

for person in data['people']:
    print(person['name'])
    print(person['phone'])
    print(person['emails'])
    print(person['has_license'])
    print(' ')


# Convert back to JSON string
print("------Convert back to JSON string------")
new_json_string = json.dumps(data)
print(new_json_string)
print(type(new_json_string))

# Pretty print JSON string
print("------Pretty Print JSON String------")
pretty_json = json.dumps(data, indent=4, sort_keys=True) # pretty print with indentation and sorted keys
print(pretty_json)