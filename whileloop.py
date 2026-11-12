
count = 0
while count < 10:
    print(count)
    count += 1
count = -1
while count < 10:
   count=count + 1
   if count == 5:
     break
   print(count)   
count = 100
found=0
while count < 130:
   count+=1
   if count%23==0:
     found=1
     break
else:
   print("No number found")

#printing loop for row and column
rows = 5    
columns = 5
i = 0
while i < rows:
    j = 0
    while j < columns:
        print("*", end=" ")
        j += 1
    print()
    i += 1

#to keep increasing the number of rows we can use while loop
rows = 5
while rows < 10:
    columns = 5
    i = 0
    while i < rows:
        j = 0
        while j < columns:
            print("*", end=" ")
            j += 1
        print()
        i += 1
    rows += 1

#for loop to print increasing number of stars in each row
for i in range(1,6):
    for j in range(i):
        print("*", end=" ")
    print()      