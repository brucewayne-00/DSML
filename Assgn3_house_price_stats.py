import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
csv_path = r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\house_price\data.csv"
df = pd.read_csv(csv_path)

print("Dataset Loaded Successfully\n")
print(df.head(), "\n")

# Select numeric columns only
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns

# Compute statistics for each numeric feature
for col in numeric_cols:
    print(f"===== Statistics for: {col} =====")
    print("Standard Deviation:", df[col].std())
    print("Variance:", df[col].var())
    print("25th Percentile:", df[col].quantile(0.25))
    print("50th Percentile (Median):", df[col].quantile(0.50))
    print("75th Percentile:", df[col].quantile(0.75))
    print("\n")

# Create histogram for each numeric column
for col in numeric_cols:
    plt.figure(figsize=(6,4))
    plt.hist(df[col], bins=20)
    plt.title(f"Histogram of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()


