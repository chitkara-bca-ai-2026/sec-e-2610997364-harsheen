#for loop to print increasing number of stars in each row
for i in range(1,6):
    for j in range(i):
        print("*", end=" ")
    print()  
#for loop to print decreasing number of stars in each row
for k in range(6,0,-1):
    for l in range(k):
       print("*", end=" ")
    print()

n=5

for r in range(1,n+1):
    for c in range(r):
        print("*", end=" ")
    print()  
#printing stars in a triangle
n = 5

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    
    for j in range(2 * i - 1):
        print("*", end="")
    
    print()
#printing stars in diamond shape
n = 5

# Upper half
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    
    for j in range(2 * i - 1):
        print("*", end="")
    
    print()

# Lower half
for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    
    for j in range(2 * i - 1):
        print("*", end="")
    
    print()     

rows = 5
columns = 5

for i in range(rows):
    for j in range(columns):
        if i == 0 or i == rows - 1 or j == 0 or j == columns - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()    