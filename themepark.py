#taking user input for theme park ticket booking
birth_year=int(input("Enter your birth year: "))
height=float(input("Enter your height in centimeters: "))
vip_pass=int(input("Do you have a VIP pass? (type 1 for yes, 0 for no): "))

#calculating age
current_year=2026
age=current_year-birth_year

#calculating height in meters
height_meters=height/100

#checking eligibility for ride
if age>=12 and height_meters>=1.2:
    print("You are eligible for the ride.")
    if vip_pass==1:
        print("You have a VIP pass. You can skip the line!")
    else:
        print("You do not have a VIP pass. Please wait in line.")

#checking child ticket or adult ticket
if age<18:
    print("You are eligible for a child ticket.")
else:
    print("You are eligible for an adult ticket.")

#checking water ride eligibility
if height_meters>=1.5 and age>=12:
    print("You are eligible for the water ride.")

#checking vip pass
if vip_pass==1:
    print("You have a VIP pass. ")

#showing visitor details
print("\n====VISITOR DETAILS====")
print("Age:",age)
print("Height in meters:",height_meters)    

#printing final details
print("\n====ACCESS DETAILS====")    
print("can enter the park:",age>=12 and height_meters>=1.2)
print("needs child ticket:",age<18)
print("needs adult ticket:",age>=18)
print("eligible for water ride:",height_meters>=1.5 and age>=12)
print("gets VIP pass:",vip_pass==1)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     