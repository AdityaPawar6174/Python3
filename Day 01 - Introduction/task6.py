# Get input for salary and age.
# if salary is >= 20000 or age <= 25

salary = int(input("Enter you Salary: "))
age = int(input("Enter you age: "))

if(salary>=20000 and age<=25):
    loan = int(input("Enter your Required LOAN Amount: "))

    if(loan <= 50000):
        print("\nYou are Eligible")
    else:
        print("\nMaximum loan amount is 50000!!!")
    
else:
    print("NOT ELIGIBLE for LOAN")
