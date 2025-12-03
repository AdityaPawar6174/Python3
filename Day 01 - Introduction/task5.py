# Get input for score of 100.
# if score is < 35 = " Poor Student"
# if score is greter than 35 but < 70 ==> "Avergae student"
# if score is greater than 70 ==> "Good stuent"

score = int(input("Enter the Score: "))
if(score<35):
    print("Poor Student")
elif(score>35 and score<70):
    print("Average Student")
elif(score>70 and score<100):
    print("Good Student")
else:
    print("Invalid Score")
