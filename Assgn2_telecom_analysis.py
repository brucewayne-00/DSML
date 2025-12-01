import pandas as pd

# Load dataset
csv_path = r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\telecom_churn\telecom_churn.csv"
df = pd.read_csv(csv_path)

print("Dataset loaded successfully.\n")

# Display first few rows (optional)
print(df.head(), "\n")

# Compute summary statistics separately for each numeric column
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

for col in numeric_cols:
    print(f"===== Statistics for: {col} =====")
    
    print("Minimum:", df[col].min())
    print("Maximum:", df[col].max())
    print("Mean:", df[col].mean())
    print("Range:", df[col].max() - df[col].min())
    print("Standard Deviation:", df[col].std())
    print("Variance:", df[col].var())
    print("25th Percentile:", df[col].quantile(0.25))
    print("50th Percentile (Median):", df[col].quantile(0.50))
    print("75th Percentile:", df[col].quantile(0.75))
    
    print("\n")
