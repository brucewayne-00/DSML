import pandas as pd

# Load dataset
csv_path = r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\house_price\data.csv"
df = pd.read_csv(csv_path)

print("\n===== Dataset Loaded Successfully =====\n")
print(df.head(), "\n")

# Identify categorical and numerical columns
categorical_cols = df.select_dtypes(include=['object']).columns
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns

print("Categorical Columns:\n", categorical_cols, "\n")
print("Numerical Columns:\n", numerical_cols, "\n")

# Select one categorical column to group by (first one in dataset)
group_column = categorical_cols[0]  # You may change this if needed

print(f"\n===== Summary Statistics Grouped by '{group_column}' =====\n")

summary_stats = df.groupby(group_column)[numerical_cols].agg(
    ['mean', 'median', 'min', 'max', 'std']
)

print(summary_stats)
