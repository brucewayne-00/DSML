import pandas as pd
import seaborn as sns

df = sns.load_dataset("iris")

print("\n===== Dataset Loaded Successfully =====\n")
print(df.head())

species_list = ["setosa", "versicolor", "virginica"]

numeric_cols = df.select_dtypes(include=["float64", "int64"]).columns

for species in species_list:
    print(f"\n===== Summary for {species.capitalize()} =====")

    subset = df[df["species"] == species]

    print("\nMean:\n", subset[numeric_cols].mean())
    print("\nStandard Deviation:\n", subset[numeric_cols].std())
    print("\nPercentiles (25th, 50th, 75th):\n", subset[numeric_cols].quantile([0.25, 0.50, 0.75]))
