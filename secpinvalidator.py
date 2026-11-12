n=int(input("ENTER A PIN: "))

first_digit=n//100
middle_digit=(n//10)%10
last_digit=n%10

if(first_digit+last_digit)== middle_digit:
    print("VALID CODE")
else:
    print("INVALID CODE")    