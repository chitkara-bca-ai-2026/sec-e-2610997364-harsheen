import math

#ways to calculate power of a number
#using pow fn
print(pow(2, 3)) 

#using ** operator
print(2 ** 3)

#using math.pow() function
print(math.pow(3, 4))

#printing value of pi
print(math.pi)

#importing from own module
import modm
print(modm.a)
print(modm.b)
print(modm.c)

print(math.fabs(-5.5)) #absolute value of a number
print(min(34,76,45,65,90)) #minimum value from a list of numbers
print(max(34,76,45,65,90)) #maximum value from a list of numbers
print(round(5.5678, 2)) #rounding a number to 2 decimal places
print(("round using f string: {:.2f}".format(5.5678))) #rounding a number to 2 decimal places using f string