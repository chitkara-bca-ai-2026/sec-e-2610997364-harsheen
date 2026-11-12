#inp=input()
#a=inp.split()
#b=[]
#for i in range(len(a)):
 #   if len(a[i])>2:
  #      b.append(int(a[i]))
#
# print(b) 
b=[int(i) for i in input().split() if len(i)<=2]
print(b)        