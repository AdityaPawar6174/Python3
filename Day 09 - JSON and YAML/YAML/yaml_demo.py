# YAML in Python3
# YAML is a human-friendly data serialization standard for all programming languages.

import yaml

yaml_string = """
people:
  - name: Aditya
    phone: "1234567890"
    emails:
      - "aditya@example.com"
      - "aditya.work@example.com"
    has_license: true
  - name: Ujjwal
    phone: "0987654321"
    emails: null
    has_license: true
  - name: Diksha
    phone: "4654354354"
    emails:
      - "diksha@example.com"
      - "diksha.work@example.com"
    has_license: false
"""

# Parse YAML string to Python object
print("------Parsing YAML string to Python object------")
data = yaml.safe_load(yaml_string)
print(data)
print(type(data))

print(type(data['people']))
for person in data['people']:
    print(person['name'])
    print(person['phone'])
    print(person['emails'])
    print(person['has_license'])
    print(' ')

# Convert back to YAML string
print("------Convert back to YAML string------")
new_yaml_string = yaml.dump(data)
print(new_yaml_string)
print(type(new_yaml_string))

# Pretty print YAML string
print("------Pretty Print YAML String------")
pretty_yaml = yaml.dump(data, sort_keys=True) # pretty print with sorted keys
print(pretty_yaml)



