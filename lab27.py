
import numpy as np

print("================================")
print("   DATA ANALYSIS & VARIATION TOOL")
print("================================")

n = int(input("How many values do you want to analyze? "))

data = []

for i in range(n):
    value = float(input("Enter value: "))
    data.append(value)

data = np.array(data)


print("\n--- Dataset Summary ---")

print("Values Entered:", data)
print("Total Count:", len(data))
print("Sum:", np.sum(data))
print("Mean (Average):", round(np.mean(data), 2))
print("Minimum:", np.min(data))
print("Maximum:", np.max(data))

variance = np.var(data)
std = np.std(data)

print("\n--- Spread / Variation Measures ---")

print("Variance (var):", round(variance, 2))
print("Std Deviation (std):", round(std, 2))

print("\nSpread Insight:")

if std < 10:
    print("Low variation (values stay close to the mean).")
else:
    print("High variation (values are widely spread out).")

above_mean = data[data > np.mean(data)]

print("\n--- Values Above Mean ---")

print("Above-mean values:", above_mean)
print("Count Above Mean:", len(above_mean))

print("================================")
