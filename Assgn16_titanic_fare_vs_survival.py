import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("titanic")

plt.figure(figsize=(6,4))
plt.hist(df["fare"], bins=30)
plt.title("Distribution of Ticket Fare")
plt.xlabel("Ticket Fare")
plt.ylabel("Frequency")
plt.show()
