import pandas as pd

csv_path = r"c:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\titanic_dataset\titanic.csv"

df = pd.read_csv(csv_path)
print("first 1")
print("rows, cols:", df.shape)
print("second 1")

print(df.head(5).to_string(index=False))
print("third  1")

print(df["Name"].head())
print("fourth 1")

print(df[["Name", "Age"]].head())
print("fifth 1")

print(df[df["Age"] > 30].head())
print("sixth 1")

print(df.sort_values(by="Age").head())
print("seventh 1")

print(df.describe())
print("eighth 1")

print(df.dtypes)
# print("ninth 1")

