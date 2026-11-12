#check if function is even or odd
def check_even_or_odd(num):
    if num % 2==0:
        return "The number is even"
    else:   
        return "The number is odd"
num= int(input("Enter a number: "))
result  = check_even_or_odd(num)
print(result)  
    

def countdown(n):
  if n <= 0:
    print("Done!")
  else:
    countdown(n - 1)
    print(n)
    

countdown(5)    