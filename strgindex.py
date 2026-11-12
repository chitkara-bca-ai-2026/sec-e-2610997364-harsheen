#string indexing
s = "Hello World"
print(s[0])  # Output: H
print(s[6])  # Output: W   

#if the string is too long to count we can print the length of the string
print(len(s))  # Output: 11

#to access the last character of the string, we can use NEGATIVE INDEXING
print(s[-1])  # Output: d
print(s[-5])  # Output: W

#to print a substring, we can use SLICING
print(s[0:5])  # Output: Hello
print(s[6:11])  # Output: World

r ="how are you"
print(r[0])
print(r[4])
print(len(r))
print(r[0:3])
print(r[4:7])
print(r[8:12])
print(r[::])
print(r[::-1])
print(r[5:0:-1])
print(r[5:0:-2])
print(r[3:6:-6])
print(r[1:2:3])
print(r[-1:-2:-3])
print(r[0::-2])
print(r[0:3:-2])

#string concatenation and repititon
first="hello"
last="world"
full=first+" "+last
print(full)
laugh="ha"*3
print(laugh)
#you cannot add a number and string directly
age="age: "+str(20)
print(age) #convert to age first

ss="great day"
ind=0
while ind<len(ss):
    print(ss[ind],end="")
    ind+=1

aa="bad day"
ind=0
while ind<len(aa):
    print(aa[ind],end="")
    ind+=1    