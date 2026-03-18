import pandas as pd
import os

# -------------------------------
# Step 1: Load the dataset
# -------------------------------
df = pd.read_csv("D:/task-1/data/raw_data.csv")  # Make sure the CSV is in the same folder

print("Original Data:")
print(df)

# -------------------------------
# Step 2: Check for missing values
# -------------------------------
print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------------
# Step 3: Check for duplicates
# -------------------------------
duplicates = df.duplicated().sum()
print(f"\nDuplicate Rows: {duplicates}")

# -------------------------------
# Step 4: Handle missing values
# -------------------------------
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Purchase_Amount'] = df['Purchase_Amount'].fillna(df['Purchase_Amount'].mean())

# -------------------------------
# Step 5: Convert 'Date' column to datetime
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')

# -------------------------------
# Step 6: Ensure output folder exists
# -------------------------------
output_folder = "../output"
os.makedirs(output_folder, exist_ok=True)

# -------------------------------
# Step 7: Save cleaned data
# -------------------------------
output_file = os.path.join(output_folder, "cleaned_data.csv")
df.to_csv(output_file, index=False)

print(f"\nCleaned data saved to {output_file}")