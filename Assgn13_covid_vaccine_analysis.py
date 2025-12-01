import pandas as pd

# Update path to correct file location
csv_path = r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\covid_vaccine_statewise\covid_vaccine_statewise.csv"
df = pd.read_csv(csv_path)

print("\n===== Dataset Loaded Successfully =====\n")

# (a) Describe the dataset
print("\n===== Description of Dataset =====\n")
print(df.describe(include='all'))

# (b) State-wise first dose vaccination count
print("\n===== State-wise First Dose Vaccination =====\n")
first_dose = df.groupby("State")["First Dose Administered"].sum()
print(first_dose.to_string())

# (c) State-wise second dose vaccination count
print("\n===== State-wise Second Dose Vaccination =====\n")
second_dose = df.groupby("State")["Second Dose Administered"].sum()
print(second_dose.to_string())
