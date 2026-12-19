import numpy as np
print("=" *45)
print("       SCIENTIFIC DATA PROCESSING TOOL        ")
print("=" *45)

n=int(input("How Many Readings Do You Want To Enter? "))
readings=[]

for i in range(n):
    value=float(input(f"Enter Reading {i+1}: "))
    readings.append(value)
arr=np.array(readings)

print("\n ---Array Details---" )
print("Original Readings: ", arr)
print("Dimensions (ndim): ",arr.ndim)
print("Shape: ",arr.shape)
print("Total Items: ",arr.size)
print("Data Type: ",arr.dtype)

baseline=np.zeros(n)
print("Baseline (zeros): ",baseline)

print("\n---Adjust Readings---")
adjustment=float(input("Enter Adjustment Value: "))
adjusted_readings=arr+adjustment
print("Adjusted Readings: ", adjusted_readings)
multiplier=float(input("Enter Multiplier Value: "))
multiplied_readings=arr*multiplier
print("Multiplied Readings: ",multiplied_readings) 
