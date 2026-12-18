
import numpy as np

print("===== IMAGE DATA PROCESSING TOOL =====")

pixels = np.arange(10, 161, 10)
image = pixels.reshape(4, 4)

print("\nOriginal 4x4 Pixel Grid:")
print(image)

print("Shape:", image.shape)
print("Dimensions:", image.ndim)

print("\nTop-left Pixel:", image[0, 0])
print("Bottom-right Pixel:", image[-1, -1])

row = int(input("\nEnter row index (0-3): "))
col = int(input("Enter column index (0-3): "))

if 0 <= row < 4 and 0 <= col < 4:
    print("Pixel value:", image[row, col])
else:
    print("Invalid row or column index!")

column = int(input("\nEnter column index (0-3): "))

if 0 <= column < 4:
    print("Vertical Column:")
    print(image[:, column])
else:
    print("Invalid column index!")
cropped = image[0:2, 0:2].copy()

print("\nOriginal Cropped Region:")
print(cropped)

brightness = int(input("\nEnter brightness value to add: "))

cropped = np.clip(cropped + brightness, 0, 255)

print("\nBrightness Adjusted Crop:")
print(cropped)

print("\nOriginal Image (Unchanged):")
print(image)

reshaped = image.reshape(2, 8)

print("\nReshaped 2x8 Matrix:")
print(reshaped)

transposed = image.T

print("\nTransposed Matrix:")
print(transposed)

flattened = image.flatten()

print("\nFlattened 1D Array:")
print(flattened)

print("Flattened Shape:", flattened.shape)

print("\n===== PROGRAM COMPLETED =====")