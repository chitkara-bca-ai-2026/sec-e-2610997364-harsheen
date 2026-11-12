#printing a table based on user input
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num*i)

#printing each character in a string
s="hello how are you"

for i in s:
    print(i)

#to print each character in single line
r="i am good thank you"
for i in r:
    print(i, end=" ")

#only printing the first word of the string
t="we had a great day"

for i in t:
    if i==" ":
        break
    print(i, end="")

#printing with spaces
h="did you check the weather today"
for i in h:
    if i==" ":
       continue
    print( i, end=" ")

#printing each word in a new line using for loop
g="we are going to the park"
for i in g:
    if i==" ":
        print()
    else:
        print(i, end="")
