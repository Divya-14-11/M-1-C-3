#take 2 input from a user weight in kgs and height in cms 
#then calculate bmi using formula bmi=weight/(height/100)**2
#if bmi<18.5 them print you are under weight
#if bmi<24.9 them print you are healthy
#if bmi<29.9 them print you are over weight
#if bmi<34.9 them print you are severly over weight
#if bmi<39.9 them print you are obese 
#else print you are severly obese 

weight=float(input("enter your weight in kgs"))
height=float(input("enter your height in cms"))
bmi=weight/(height/100)**2
if bmi<18.5:
    print("you are under weight")
elif bmi<24.9:
    print("you are healthy")
elif bmi<29.9:
    print("you are over weight")
elif bmi<34.9:
    print("you are severly over weight")
elif bmi<39.9:
    print(" you are obese ")
else:
    print("you are severly obese ")