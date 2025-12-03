# Integer Data Type
price = 100
print(type(price))

best_price = int(99.99)
print(type(best_price))
print(isinstance(best_price, int))

# Float Data Type
gpa = 9.8
print(type(gpa))
print(abs(gpa))
print(round(gpa))

# Complex Data Type
comp_value = 3 + 4j
print(type(comp_value))
print(comp_value.real)
print(comp_value.imag)
print(isinstance(comp_value, complex))

# Math Module
import math
gpa = 9.0
print(math.pi)
print(math.ceil(gpa))
print(math.floor(gpa))
print(math.sqrt(gpa))
print(math.pow(2, 3))
print(math.log10(1000))


# Numeric Conversion
zip = "423106"
print(type(zip))
zip_code = int(zip)
print(type(zip_code))
print(zip_code)