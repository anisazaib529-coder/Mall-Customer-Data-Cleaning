import pandas as pd

# Load the dataset
df = pd.read_csv("data/Mall_Customers.csv")

# Display first 5 rows
print(df.head())
# Check dataset information
print("\nDataset Information:")
print(df.info())

# Check number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Check column names
print("\nColumn Names:")
print(df.columns)

# Check statistical summary
print("\nStatistical Summary:")
print(df.describe())
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
# Check unique values in Genre
print("\nUnique Genre Values:")
print(df["Genre"].unique())

# Count each category
print("\nGenre Counts:")
print(df["Genre"].value_counts())
print("\nAge Range:")
print(df["Age"].min(), df["Age"].max())

print("\nIncome Range:")
print(df["Annual Income (k$)"].min(),
      df["Annual Income (k$)"].max())

print("\nSpending Score Range:")
print(df["Spending Score (1-100)"].min(),
      df["Spending Score (1-100)"].max())
# Clean column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace(r"[()]", "", regex=True)
)

df = df.rename(columns={"genre": "gender"})

print("\nUpdated Column Names:")
print(df.columns)
# Save cleaned dataset
df.to_csv("data/cleaned_mall_customers.csv", index=False)

print("\nCleaned dataset saved successfully!")
# Verify cleaned dataset
cleaned_df = pd.read_csv("data/cleaned_mall_customers.csv")

print("\nFinal Dataset:")
print(cleaned_df.head())

print("\nFinal Shape:")
print(cleaned_df.shape)