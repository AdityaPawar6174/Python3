# Get a input for score pencentage. Only if the percentage is greater than or equal to 70,
# get input for his/her name, department and location then print you are eligible.
# If not print you are not eligible

percentage = float(input("Enter your score percentage: "))

if(percentage >= 70):
    name = input("Enter your name: ")
    department = input("Enter your department: ")
    location = input("Enter your location: ")
    print("You are eligible.")
else:
    print("You are not eligible.")