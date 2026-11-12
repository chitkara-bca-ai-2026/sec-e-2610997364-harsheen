target=7
for i in range(1, 11):
     if i== target:
         print("Target number found:", i)
         break
     else:
        print("Target number not found in the range.")
# when target in not in range
target=7
for i in range(1, 11):
     if i== target:
         print("Target number found:", i)
         continue
     else:
        print("Target number not found in the range.")        

     