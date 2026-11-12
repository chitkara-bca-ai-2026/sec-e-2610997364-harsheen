ss="programming"
print(ss.find("gram"))

#prints the first occurance
print(ss.find("m"))

#for invalid character it prints -1
print(ss.find("h"))

#it is case sensative
print(ss.find("G"))

#making a condition
print(ss.find("G")!=-1) #since it is equal,it prints false
print(ss.find("G")==-1)

#to print how many times a character repeats itself
print(ss.count("g"))