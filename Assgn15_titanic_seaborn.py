import seaborn as snb
import matplotlib.pyplot as plt

df=snb.load_dataset("titanic")

print(df.head())

plt.figure(figsize=(6,4))
snb.countplot(x="survived",data=df)
plt.title("survival overall")
plt.show()

plt.figure(figsize=(6,4))
snb.countplot(x="sex",hue="survived",data=df)
plt.title("survival on basis of gender")
plt.show()

plt.figure(figsize=(6,4))
snb.boxplot(y="age",x="survived",data=df)
plt.title("survival on basis of age")
plt.show()

plt.figure(figsize=(6,4))
snb.countplot(x="class",hue="survived",data=df)
plt.title("survival on basis of class")
plt.show()
