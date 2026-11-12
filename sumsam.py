#sum of numbers of a single variable using modulus operator
num = 2610997364
total = 0
while num > 0:
    total += num % 10
    num //= 10
print("Sum of digits:", total)

#using user input to find the sum of digits
num2 = int(input("Enter a number: "))
total2 = 0
while num2 > 0:
    total2 += num2 % 10
    num2 //= 10
print("Sum of digits:", total2)
