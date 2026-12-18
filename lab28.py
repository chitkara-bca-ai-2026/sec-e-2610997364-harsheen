
import pandas as pd

print("======================================")
print(" EMPLOYEE RECORD MANAGEMENT SYSTEM")
print("======================================")


data = {
    "Emp_ID": [101, 102, 103, 104, 105, 106],
    "Name": ["Aman", "Priya", "Karan", "Simran", "Vikram", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "Finance"],
    "Salary": [50000, 45000, 60000, 55000, 48000, 65000]
}

df = pd.DataFrame(data)

print("\n--- Employee Records ---")
print(df.to_string(index=False))


print("\n--- Basic Table Details ---")

print("Shape:", df.shape)
print("Columns:", list(df.columns))

print("\nFirst 3 Rows:")
print(df.head(3))


print("\n--- Salary Summary ---")

print("Average Salary:", df["Salary"].mean())
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())

df["Bonus"] = df["Salary"] * 0.10

print("\n--- Updated Table with 10% Bonus ---")
print(df.to_string(index=False))

dept = input("\nEnter Department to search (IT / HR / Finance): ")

result = df[df["Department"] == dept]

print("\n--- Employees in", dept, "Department ---")

if not result.empty:
    print(result.to_string(index=False))
else:
    print("No employees found in this department.")

print("\n======================================")
print(" PROGRAM COMPLETED")
print("======================================")