# take an interger from the user 
# check if a number is greater than 50 or less than 50
# if a number is greater than 50 then check a number is even or odd

number1=int(input("enter an integer"))
if number1>50:
    print("the number is greater than 50")
    if number1%2==0:
        print("the number is even")
else :
    print("the number is less than 50")