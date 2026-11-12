import math
#taking user input
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))

#first number raised to the power of second number
print(math.pow(a, b))

#square root of first number
print(math.sqrt(a))

#round up the first number divided by second number
print(math.ceil(a/b))

#floor down the first number divided by second number
print(math.floor(a/b))

#absolute difference between first and second number
print(math.fabs(a-b))

#area of circle with radius as first number
print(math.pi * math.pow(a, 2))

#printing the calculated values
print("First number raised to the power of second number:", math.pow(a, b))
print("Square root of first number:", math.sqrt(a))
print("Round up the first number divided by second number:", math.ceil(a/b))
print("Floor down the first number divided by second number:", math.floor(a/b))
print("Absolute difference between first and second number:", math.fabs(a-b))
print("Area of circle with radius as first number:", math.pi * math.pow(a, 2))