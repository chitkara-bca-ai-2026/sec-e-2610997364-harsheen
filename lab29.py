import pandas as pd
df = pd.read_csv("lab29.csv")
print("\n--- 1. All Sales Transactions ---")
print("\nDataset Shape:", df.shape)
print("\nFirst 5 Rows:",df.head().to_string(index=False))

min_amt = float(input("\nEnter minimum amount to filter: "))
filtered_df = df[df["Amount"] >= min_amt]
print("\n--- 2. Transactions with Amount >=", min_amt, "---")
print("Total Matching Records:", len(filtered_df))
city = input("\nEnter City name to filter: ")
city_df = df[
    (df["City"] == city) &
    (df["Amount"] >= min_amt)
]
print("\n--- 3. Transactions in", city,"with Amount >=", min_amt, "---")
print("Total Matching Records:", len(city_df))