import re

text = "The rain in Srilanka"
y = re.search("^The .* Srilanka$", text)

# if y:
#     print(y)
# else:
#     print("not found")

print(re.split("\\s", text))
print(re.sub("\\s", "|", text))