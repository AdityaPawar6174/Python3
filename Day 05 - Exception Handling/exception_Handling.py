# Exception Handling 

# program 1 
try:
    a=input("Enter first string: ")
    b=input("Enter second string: ")
    print(a+b)
except Exception as e:
    print("something went wrong:", e)

# program 2 -> ValueError
try:
    a = int(input("Enter string (to see ValueError): "))
except ValueError as e:
    print("ValueError",e)

# program 3 -> TypeError, ValueError, NameError
try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    c = input("Enter c: ")
    print(c / a)
    print(d)
except ValueError as v:
    print("ValueError",v)
except TypeError as t:
    print("Type Error", t)
except Exception as e:
    print("Something went wrong: ", e)
finally:
    print("finally program executed...")

# program 4 -> NameError
try: 
    print(x)
except NameError as n:
    print("NameError", n)


# program 5 -> ZeroDivisionError
x = 10
try:
    print(x/0)
except ZeroDivisionError as z:
    print("please do not devide by 0")
except Exception as e:
    print("something went wrong:", e)
else:
    print("No error occurred")
finally:
    print("Execution completed")