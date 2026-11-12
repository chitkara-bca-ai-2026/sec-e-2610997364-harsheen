#reverse the numbers
num = 2610997364
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print("Reversed number:", rev)

#based on user input
num2 = int(input("Enter a number: "))
rev2 = 0
while num2 > 0:
    rev2 = rev2 * 10 + num2 % 10
    num2 //= 10
print("Reversed number:", rev2)    