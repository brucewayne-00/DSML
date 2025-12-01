
# assgn 1
# import pandas as pd
# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\titanic_dataset\titanic.csv"

# df=pd.read_csv(csv_path)

# print("rows , cols :", df.shape)
# print(df.head(5).to_string(index="True"))
# print(df["Name"].head())
# print(df[["Name","Sex"]].head())
# print(df[df["Age"]<30].head())
# print(df.sort_values(by="Age").head())
# print(df.describe())
# print(df.dtypes)








# assgn 2
# import pandas as pd

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\telecom_churn\telecom_churn.csv"

# df=pd.read_csv(csv_path)
# print(df.head())

# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns

# for cols in numeric_cols:

#     print(f"===statics for :{cols}===")

#     print("minimum,df[cols].min()")
#     print("maximum,df[cols],max()")
#     print("mean,df[cols].mean()")
#     print("range" ,df[cols].max()-df[cols].min())
#     print("standard deviation",df[cols].std())
#     print("variance",df[cols].var())
#     print("25th percentile",df[cols].quantile(0.25))
#     print("50th percentile",df[cols].quantile(0.50))
#     print("75th percentile",df[cols].quantile(0.75))


#     print("\n")




# assgn 3
# import pandas as pd
# import matplotlib.pyplot as plt

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\house_price\data.csv"

# df=pd.read_csv(csv_path)
# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns

# for cols in numeric_cols:
#     print(f"===statics for  {cols}===")
#     print("standart deviation",df[cols].std())
#     print("variance",df[cols].var())
#     print("25th percentiles : " ,df[cols].quantile(0.25))
#     print("50th percentiles : " ,df[cols].quantile(0.50))
#     print("75th percentiles : " ,df[cols].quantile(0.75))

#     print("\n")

# for cols in numeric_cols:
#     plt.figure(figsize=(6,4))
#     plt.hist(df[cols],bins=20)
#     plt.title(f"histogarm of {cols}")
#     plt.xlabel(cols)
#     plt.ylabel("frequency")
#     plt.show()    





# asgn 11

# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# df=sns.load_dataset("iris")

# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns

# for cols in numeric_cols:

#     plt.figure(figsize=(6,4))
#     plt.hist(df[cols],bins=20)
#     plt.title(f"histogram of {cols}")
#     plt.xlabel(cols)
#     plt.ylabel("frequency")
#     plt.show()



# assgn 12
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt

# df=sns.load_dataset("iris")
# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns

# for cols in numeric_cols:
#     plt.figure(figsize=(6,4))
#     sns.boxplot(x=df[cols])
#     plt.title(f"boxplot of {cols}")
#     plt.xlabel(cols)
    
#     plt.show()






# # assgn 13 14
# import pandas as pd

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\covid_vaccine_statewise\covid_vaccine_statewise.csv"
# df=pd.read_csv(csv_path)

# print(df.describe(include="all"))
# print("\n")
# print("\n")
# print("\n")
# print("\n")

# print("====first dose administered=====")
# print(df.groupby("State")["First Dose Administered"].sum().to_string())

# print("\n")
# print("\n")
# print("\n")
# print("\n")

# print("====second dose administered=====")
# print(df.groupby("State")["Second Dose Administered"].sum().to_string())




#assgn 15
# import seaborn as snb
# import matplotlib.pyplot as plt

# df=snb.load_dataset("titanic")
# print(df.head())

# plt.figure(figsize=(6,4))
# snb.countplot(x="survived",data=df)
# plt.title("survival overall")
# plt.show()

# plt.figure(figsize=(6,4))
# snb.countplot(x="sex",hue="survived",data=df)
# plt.title("survival on basis of gender")
# plt.show()

# plt.figure(figsize=(6,4))
# snb.boxplot(y="age",x="survived",data=df)
# plt.title("survival on basis of age")
# plt.show()

# plt.figure(figsize=(6,4))
# snb.countplot(x="class",hue="survived",data=df)
# plt.title("survival on basis of class")
# plt.show()






# assgn 16
# import seaborn as snb
# import matplotlib.pyplot as plt

# df=snb.load_dataset("titanic")

# plt.figure(figsize=(6,4))
# plt.hist(df["fare"],bins=30)
# plt.title("fare distribution")
# plt.xlabel("ticket price")
# plt.ylabel("frequency")
# plt.show()






# assgn 18
# import pandas as pd

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\house_price\data.csv"

# df=pd.read_csv(csv_path)
# print(df.head(5))

# categorical_cols=df.select_dtypes(include=["object"]).columns

# numerical_cols=df.select_dtypes(include=["int64","float64"]).columns

# print("categorical data : ",categorical_cols)
# print("numerical data : ",numerical_cols)

# group_col=categorical_cols[0]

# summary_stats=df.groupby(group_col)[numerical_cols].agg([ "mean","median","min","max"])

# print("summary statistics : ",summary_stats)







# # assgn 19
# import pandas as pd
# import seaborn as snb

# df=snb.load_dataset("iris")
# print("==== print some dataset ====")
# print(df.head(5))

# species_list=["setosa","versicolor","virginica"]

# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns

# for species in species_list:
#     print(f"\n summary for species {species.capitalize()}")
#     subset=df[df["species"]==species]

#     print(" species means : ",subset[numeric_cols].mean())
#     print(" species std deviation :",subset[numeric_cols].std())
#     print("\n percentiles 25th  50th 75th ",subset[numeric_cols].quantile([0.25 ,0.50 , 0.75]))
    






# # assgn 20 21
# import pandas as pd
# import seaborn as snb
# from sklearn.cluster import KMeans

# df = snb.load_dataset("iris")
# numeric_df = df.select_dtypes(include=["float64","int64"])

# kmeans=KMeans(n_clusters=4,init="random",n_init=1,max_iter=10,random_state=42)

# kmeans.fit(numeric_df)
# print("=== final centers of dataset ===")
# print("\n")
# print("\n")
# centers=pd.DataFrame(kmeans.cluster_centers_,columns=numeric_df.columns)

# print(centers)





# # assgn 5
# from sklearn.tree import DecisionTreeClassifier

# X=[  [21, 1, 0, 0],   # Example dummy values
#     [25, 2, 0, 1],
#     [19, 1, 1, 0],
#     [35, 3, 0, 1],
#     [45, 1, 1, 1],
#     [50, 2, 0, 0],
#     [29, 3, 1, 1]

# ]

# y=["No","No","yes","yes","yes","No","yes"]
# model=DecisionTreeClassifier()
# model.fit(X,y)

# test_data=[[18,1,0,1]]
# prediction=model.predict(test_data)

# print("predicted value : ",prediction[0])





# # assgn 6
# from sklearn.tree import DecisionTreeClassifier

# X=[  [18, 1, 0, 0],   # Example encoded rows (replace if needed)
#     [22, 3, 0, 1],
#     [19, 1, 1, 0],
#     [35, 3, 0, 1],
#     [45, 1, 1, 1],
#     [50, 2, 0, 0],
#     [29, 2, 1, 1]

# ]

# y=["No","No","yes","yes","yes","No","yes"]
# model=DecisionTreeClassifier()
# model.fit(X,y)

# test_data=[[40,2,0,1]]
# prediction=model.predict(test_data)

# print("predicted value : ",prediction[0])







# # assgn 9 
# import math

# P=[[0.1,0.6],[0.15,0.71],[0.08,0.9],[0.16, 0.85],[0.2,0.3],[0.25,0.5],[0.24,0.1],[0.3,0.2]]

# m1=P[0]
# m2=P[7]

# c1,c2=[],[]
# for p in P:
#     d1=math.dist(p,m1)
#     d2=math.dist(p,m2)
#     (c1 if d1<d2 else c2).append(p)

# m1_new=(sum(x for x,y in c1)/len(c1),sum(y for x,y in c1)/len(c1))    
# m2_new=(sum(x for x,y in c2)/len(c2),sum(y for x,y in c2)/len(c2))    

# print("\ncluster 1:",c1)
# print("\n cluster 2:",c2)
# print("\n centroid 1:", m1_new)
# print("\n centroid 2:", m2_new)

# if ([0.25,0.5] in c1):
#     print("\np[5] belongs  in c1")
# else:
#     print(" p[5] belongs in c2 ")     



# # assgn 10
# import math
# P = [(2,10),(2,5),(8,4),(5,8),(7,5),(6,4),(1,2),(4,9)]

# m1=P[0]
# m2=P[3]
# m3=P[6]

# c1,c2,c3=[],[],[]
# for p in P:
#     d1=math.dist(p,m1)
#     d2=math.dist(p,m2)
#     d3=math.dist(p,m3)

#     if(d1<d2 and d2<d3):
#         c1.append(p)
#     elif(d2<d3 and d2<d1):
#         c2.append(p)        
#     else:
#         c3.append(p)        

# def mean(cluster):
#     return (sum(x for x,y in cluster)/len(cluster),sum(y for x,y in cluster)/len(cluster))

# m1_new=mean(c1)
# m2_new=mean(c2)    
# m3_new=mean(c3)    

# print("\n centroid 1:",m1_new)
# print("\n centroid 2:",m2_new)
# print("\n centroid 3:",m3_new)
# print("\n cluster 1: ", c1)
# print("\n cluster 2: ", c2)
# print("\n cluster 3: ", c3)

# P6=[6, 4]
# if(P6 in c1):
#     print(" P6 in cluster c1")
# else:
#     print(" P6 in cluster c2")
     






























#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------  
# assgn1
# import pandas as pd
# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\titanic_dataset\titanic.csv"

# df=pd.reda_csv(csv_path)
# print("rows, cols : ",df.shape)
# print(df.head())
# print(df["Name"].head())
# print(df[["Name","Age"]].head())

# print(df[df["Age"]>30].head())
# print(df.sort_values(by="Age").head())
# print(df.describe())
# print(df.dtypes)


# assgn 2
# import pandas as pd

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\telecom_churn\telecom_churn.csv"

# df=pd.read_csv(csv_path)
# print("data loaded uccessfully !!")
# print(df.head(2))

# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns

# for col in numeric_cols:
#     print("=== summary statistics ===")
#     print("\nminimum values :",df[col].min())
#     print("\nmaximum values :",df[col].max())
#     print("\n range:",df[col].max()-df[col].min())
#     print("\n standard deviation :",df[col].std())
#     print("\n variance : ",df[col].var())
#     print("\n 25th percentile : ",df[col].quantile(0.25))
#     print("\n 50th percentile : ",df[col].quantile(0.50))
#     print("\n 75th percentile : ",df[col].quantile(0.75))







# assgn 3
# import pandas as pd
# import matplotlib.pyplot as plt
# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\house_price\data.csv"

# df=pd.read_csv(csv_path)
# numeric_cols=df.select_dtypes(include=["float64","int64"])

# for col in numeric_cols:
#        print("==== summary statistics ====")
#        print("\n minimum value",df[col].min())
#        print("\n maximum value",df[col].max())

#        print("\n range value",df[col].max()-df[col].min())
#        print("\n standard deviation",df[col].std())
#        print("\nvariance",df[col].var())
#        print("\n 25th percentile",df[col].quantile(0.25))
#        print("\n 50th percentile",df[col].quantile(0.5))
#        print("\n 75th percentile",df[col].quantile(0.75))

# for col in numeric_cols:
#     plt.figure(figsize=(6,4))
#     plt.hist(df[col] , bins=20)
#     plt.title(f"histogram for {col}")
#     plt.xlabel(col)
#     plt.ylabel("frequency")
#     plt.show()




# assgn 5
# from sklearn.tree import DecisionTreeClassifier
# #   age income gender maritalstatus
# X=[
#     [21,1,0,0],
#     [25,2,0,1],
#     [19,1,1,0],
#     [15,2,1,1],
#     [25,4,0,1],
#     [23,1,1,0],
#     [18,2,1,1]
#     # [38,4,0,1]
# ]
# y=["no","no","no","yes","yes","no","yes"]

# model=DecisionTreeClassifier()
# model.fit(X,y)

# test_data=[[18,2,1,0]]
# prediction=model.predict(test_data)
# print("predicted value : ",prediction[0])



# assgn 6
# from sklearn.tree import DecisionTreeClassifier

# X=[
#     [18,1,0,1],
#     [28,2,1,0],
#     [33,3,0,0],
#     [40,4,1,1],
#     [42,5,1,0],
#     [19,2,1,0],
#     [22,3,0,1]
# ]

# Y=["no","no","no","no","yes","no","no"]
# model=DecisionTreeClassifier()
# model.fit(X,Y)

# test_data=[[37,4,1,1]]

# prediction=model.predict(test_data)
# print("preducted values : ",prediction[0])



# # assgn 9
# import math
# P=[[0.1,0.6], [0.15,0.71], [0.08,0.9],[0.16, 0.85],
# [0.2,0.3], [0.25,0.5], [0.24,0.1], [0.3,0.2]]

# m1=P[0]
# m2=P[7]

# c1,c2=[],[]

# for  p in P:
#     d1=math.dist(p,m1)
#     d2=math.dist(p,m2)

#     if(d1<d2):
#         c1.append(p)
#     else:
#         c2.append(p)

# def mean(cluster):

#     return (sum(x for x,y in cluster)/len(cluster),sum(y for x,y in cluster)/len(cluster))
    
# m1_new=mean(c1)
# m2_new=mean(c2)

# print("\n centroid 1 : ",m1_new)
# print("\n centroid 2 : ",m2_new)
# print("\n cluster 1 : ",c1)
# print("\n cluster 2 : ",c2)

# p6=[0.25,0.5]
# if(p6 in c1):
#     print("\n P6 belongs to cluster 1")
# else:
#     print("\n P6 belongs to cluster 2")




# # assgn 10
# import math

# P=[[2, 10], [2, 5], [8, 4], [5, 8], [7,5], [6, 4], [1, 2],
# [4, 9]]

# m1=P[0]
# m2=P[3]
# m3=P[6]
# c1,c2,c3=[],[],[]

# for p in P:
#     d1=math.dist(p,m1)
#     d2=math.dist(p,m2)
#     d3=math.dist(p,m3)
    
#     if(d1<d2 and d1<d3):
#         c1.append(p)
#     elif(d2<d3 and d2<d1):
#         c2.append(p)
#     else:
#         c3.append(p)

# def mean(cluster):
#   return (sum(x for x,y in cluster)/len(cluster),sum(y for x,y in cluster)/len(cluster))

# m1_new=mean(c1)  
# m2_new=mean(c2)  
# m3_new=mean(c3)  

# print("\n NEW CENTROID 1 : ",m1_new)
# print("\n NEW CENTROID 2 : ",m2_new)
# print("\n CLUSTER 1 : ",c1)
# print("\n CLUSTER 2 : ",c2)

# P6=[6, 4]
# if(P6 in c1):
#     print("\n P6 belongs to cluster 1")
# else:
#     print("P6 belongs to cluster 2")    





# assgn 11
# import pandas as pd
# import seaborn as snb
# import matplotlib.pyplot as plt

# df=snb.load_dataset("iris")
# print(df.head())

# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns
# for col in numeric_cols:
#     plt.figure(figsize=(6,4))
#     plt.hist(df[col],bins=20)
#     plt.title(f"Histogram for {col}")
#     plt.xlabel(col)
#     plt.ylabel("frequency")
#     plt.show()



# assgn 12
# import pandas as pd
# import seaborn as snb
# import matplotlib.pyplot as plt

# df=snb.load_dataset("iris")
# print(df.head())

# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns
# for col in numeric_cols:
#     plt.figure(figsize=(6,4))
#     snb.boxplot(x=df[col])
#     plt.title(f"boxplot for {col}")
#     plt.xlabel(col)
#     # plt.ylabel("frequency")
#     plt.show()






# assgn 13
# import pandas as pd

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\covid_vaccine_statewise\covid_vaccine_statewise.csv"

# df=pd.read_csv(csv_path)
# print(df.head(7))

# print("\n dataset description ")
# print(df.describe())

# print(df.groupby("State")["First Dose Administered"].sum().to_string())
# print("\n")
# print("\n")
# print("\n")

# print(df.groupby("State")["Second Dose Administered"].sum().to_string())




# assgn 14
# import pandas as pd

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\covid_vaccine_statewise\covid_vaccine_statewise.csv"

# df=pd.read_csv(csv_path)

# print(df.describe())
# print(df.head())
# print("\n")
# print("\n")
# print("\n")

# print(df.groupby("State")["Male Vaccinated"].sum())
# print(df.groupby("State")["Female Vaccinated"].sum())






# # assgn 15
# import seaborn as snb
# import matplotlib.pyplot as plt


# df=snb.load_dataset("titanic")
# print(df.head())

# plt.figure(figsize=(6,4))
# snb.countplot(x="survived", data=df)
# plt.title("survival overall rate")
# plt.show()



# plt.figure(figsize=(6,4))
# snb.countplot(x="sex",hue="survived" ,data=df)
# plt.title("survival overall rate")
# plt.show()

# plt.figure(figsize=(6,4))
# snb.boxplot(x="age",hue="survived" ,data=df)
# plt.title("survival overall rate")
# plt.show()

# plt.figure(figsize=(6,4))
# snb.countplot(x="survived",hue="class",data=df)
# plt.title("survival overall rate")
# plt.show()



# # assgn 16
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as snb

# df=snb.load_dataset("titanic")
# print(df.head())


# plt.figure(figsize=(6,4))
# plt.hist(df["fare"],bins=30)
# plt.title("survival vs fare price")
# plt.xlabel("survical")
# plt.ylabel("fare")
# plt.show()



# assgn 17 
# TP=1
# TN=90
# FP=1
# FN=8

# print("Accuracy",(TP+TN)/(TP+TN+FN+FP)*100)
# print("Error rate",(1-(TP+TN)/(TP+TN+FN+FP))*100)
# print("Precision",(TP)/(TP+FN))
# print("Recall",(TP)/(TP+FP))






# # assgn22
# TP=90
# TN=9560
# FP=140
# FN=210

# print("Accuracy",(TP+TN)/(TP+TN+FN+FP)*100)
# print("Error rate",(1-(TP+TN)/(TP+TN+FN+FP))*100)
# print("Precision",(TP)/(TP+FN))
# print("Recall",(TP)/(TP+FP))





# #  assgn 18
# import pandas as pd

# csv_path=r"C:\Users\Lalit Choudhary\OneDrive\Desktop\dsml_practical_exam\house_price\data.csv"

# df=pd.read_csv(csv_path)
# print(df.head(5))

# categorical_cols=df.select_dtypes(include=["object"]).columns
# numerical_cols=df.select_dtypes(include=["int64","float64"]).columns

# group_col = categorical_cols[0]

# summary_stats=df.groupby(group_col)[numerical_cols].agg(["mean","min","max","std","var"])
# print("summary statistics : ",summary_stats)





# # assgn 19
# import pandas as pd
# import seaborn as snb

# df=snb.load_dataset("iris")

# species_list=["setosa","versicolor","virginica"]
# numeric_cols=df.select_dtypes(include=["float64","int64"]).columns

# for species in species_list:
#     print(f"===summary for {species.capitalize()}")
#     subset=df[df["species"]==species]
#     print("\n minimum value : ",subset[numeric_cols].min())
#     print("\n maximum value : ",subset[numeric_cols].max())
#     print("\n 25th percentile : ",subset[numeric_cols].quantile(0.25))
#     print("\n 50th percentile : ",subset[numeric_cols].quantile(0.5))
#     print("\n 75th percentile : ",subset[numeric_cols].quantile(0.75))




# # assgn 20 21
# import pandas as pd
# import seaborn as snb
# from sklearn.cluster import KMeans

# df=snb.load_dataset("iris")

# numeric_cols=df.select_dtypes(include=["float64","int64"])
# kmeans=KMeans(n_clusters=4,init='random',n_init=1,max_iter=10,random_state=42)

# kmeans.fit(numeric_cols)
# centers=pd.DataFrame(kmeans.cluster_centers_ ,columns=numeric_cols.columns)
# print("\n centers : ",centers)







#assgn 4 decision tree

import math

data = [
    [21,1,0,0,"no"],
    [25,2,0,1,"no"],
    [19,1,1,0,"no"],
    [15,2,1,1,"yes"],
    [25,4,0,1,"yes"],
    [23,1,1,0,"no"],
    [18,2,1,1,"yes"]
]

attributes = ["Age", "Income", "Gender", "Marital"]

def entropy(dataset):
    total = len(dataset)
    yes = sum(1 for row in dataset if row[-1] == "yes")
    no = total - yes

    if yes == 0 or no == 0:
        return 0

    p_yes = yes/total
    p_no = no/total

    return -(p_yes*math.log2(p_yes) + p_no*math.log2(p_no))


def info_gain(dataset, index):
    total_entropy = entropy(dataset)
    values = set(row[index] for row in dataset)

    weighted_entropy = 0
    for val in values:
        subset = [row for row in dataset if row[index] == val]
        weighted_entropy += (len(subset)/len(dataset)) * entropy(subset)

    return total_entropy - weighted_entropy


gains = {attr: info_gain(data, i) for i, attr in enumerate(attributes)}

print("Information Gain for each attribute:")
for key, value in gains.items():
    print(key, "=", round(value,4))

# Root Node
root = max(gains, key=gains.get)

print("\nRoot node of the Decision Tree =", root)
import math


data = [
    [21,1,0,0,"no"],
    [25,2,0,1,"no"],
    [19,1,1,0,"no"],
    [15,2,1,1,"yes"],
    [25,4,0,1,"yes"],
    [23,1,1,0,"no"],
    [18,2,1,1,"yes"]
]

attributes = ["Age", "Income", "Gender", "Marital"]

# -----------------------------
# Entropy Function
# -----------------------------
def entropy(dataset):
    total = len(dataset)
    yes = sum(1 for row in dataset if row[-1] == "yes")
    no = total - yes

    if yes == 0 or no == 0:
        return 0

    p_yes = yes/total
    p_no = no/total

    return -(p_yes*math.log2(p_yes) + p_no*math.log2(p_no))


# -----------------------------
# Information Gain Function
# -----------------------------
def info_gain(dataset, index):
    total_entropy = entropy(dataset)
    values = set(row[index] for row in dataset)

    weighted_entropy = 0
    for val in values:
        subset = [row for row in dataset if row[index] == val]
        weighted_entropy += (len(subset)/len(dataset)) * entropy(subset)

    return total_entropy - weighted_entropy


# -----------------------------
# Calculate IG for each attribute
# -----------------------------
gains = {attr: info_gain(data, i) for i, attr in enumerate(attributes)}

print("Information Gain for each attribute:")
for key, value in gains.items():
    print(key, "=", round(value,4))

# Root Node
root = max(gains, key=gains.get)

print("\nRoot node of the Decision Tree =", root)
