import yaml

python_data = {
    'product': 'Laptop',
    'price': 999.99,
    'features': ['16GB RAM', '512GB SSD', 'Intel i7'],
}

# To a YAML string
yaml_output = yaml.dump(python_data)
print("YAML Output:")
print(yaml_output)

# to a file
with open('output.yaml', 'w') as file:
    yaml.dump(python_data, file)