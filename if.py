#taking user input
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote")

else:
    print("You are not eligible to vote")  

#finding the age difference
age_difference = 18 - age
print("You need to wait for", age_difference, "years to be eligible")

#using elif 
num=3
if num > 0:
    print("The number is positive")
elif num < 0:
    print("The number is negative")
else:
    print("The number is zero")

#nested if
marks = int(input("Enter your marks: "))
if marks >=0 and marks <= 100:
    if marks >= 40 and marks <= 100:
        print("You have passed the exam")
    else:
        print("You have failed the exam")
else:
    print("Invalid marks. Please enter marks between 0 and 100.")
    



