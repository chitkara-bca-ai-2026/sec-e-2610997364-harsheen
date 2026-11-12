password=input("Enter Password: ")

founduppercase=False
foundlowercase=False
founddigit=False
foundspc=False
foundspace=False
if len(password)<=8:
    print("password is long enough")
else:
    print("password must be 8 characters long")    
for i in password:
    if i.isupper():
        founduppercase=True
for i in password:
    if i.islower():
        foundlowercase=True  
for i in password:
    if i.isdigit():
        founddigit=True        
for i in password:
    if i.isspace():
        foundspace=True              

if founduppercase and foundlowercase and founddigit and foundspc:
    print("Valid")
elif not founduppercase:
    print("Enter atleast one uppercase character")   
elif not foundlowercase:
    print("Enter atleast one lowercase character")  
elif not founddigit:
    print("Enter atleast one digit")  
elif not foundspc:
    print("Enter a special character")   
elif foundspace:
    print("Cannot enter space use a valid character")           
else:
    print("Invalid")            