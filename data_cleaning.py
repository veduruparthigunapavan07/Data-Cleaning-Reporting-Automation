import pandas as pd
# Load dataset
df = pd.read_csv("dataset.csv")

print("Original Dataset")
print(df.head())

# Missing values
print("\nMissing Values")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing numerical values
for col in df.select_dtypes(include='number').columns:
    df[col] = df[col].fillna(df[col].mean())

# Save cleaned data
df.to_csv("cleaned_dataset.csv", index=False)

print("\nData Cleaned Successfully")