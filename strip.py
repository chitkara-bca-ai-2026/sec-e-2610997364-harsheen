name=""

while name=="":
    print("Name cannot be empty. Please enter your name.")
    name=input("Enter your name: ")
    name1=name.strip() #strip removes unwanted spaces
    #to remove specific space from left or right side use lstrip or rstrip
    name2=name.lstrip()
    name3=name.rstrip()
print("name is", name1)
print("name is", name2)
print("name is", name3)



