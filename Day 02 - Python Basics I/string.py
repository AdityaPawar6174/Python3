# String Data Type

first_name = "Aditya"
last_name = "Pawar"

print(type(first_name))
print(type(last_name))

# concatenation

full_name = first_name + " " + last_name
print(full_name)


decade = str(1980)
print(type(decade))
print(decade)

statement = "I like the rock music from the " + decade + "s."
print(statement)


print("I\'m Sudha \t Welcome \n to Python Programming")


# String Methods

sentence = "Python is a popular programming language."

print(sentence.upper())
print(sentence.lower())
print(sentence.title())
print(sentence.replace("Python", "Python 3"))
print(len(sentence))
print(sentence.lstrip())
print(sentence.rstrip())
print(sentence.strip())
print(sentence.split(" "))
print(sentence.find("popular"))
print(sentence.count("a"))
print(sentence.startswith("Python"))
print(sentence.endswith("language."))
print(sentence.index("programming"))
print(sentence.capitalize())
print(sentence.isalpha())
print(sentence.isdigit())