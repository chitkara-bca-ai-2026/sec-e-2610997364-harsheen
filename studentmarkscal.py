#Student marks calculator
#taking user input 
name=input("enter your name: ")
roll_number=input("enter your roll number: ")
age=input("enter your age: ")
math=input("enter marks for math: ")
science=input("enter marks for science: ")
english=input("enter marks for english: ")

#calculating total marks
total=float(math)+float(science)+float(english)

#calculating the percentage
percentage=(total/300)*100

#calculating the average marks
average=total/3
#displaying the result
print("\nStudent name:",name)
print("Roll number:",roll_number)
print("Age:",age)
print("Math marks:",math)
print("Science marks:",science)
print("English marks:",english)
print("Total marks:",total,"/300")
print("Percentage:",percentage,"%")
print("Average marks:",average)