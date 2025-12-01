#  10. Write a program to do the following: You have given a collection of 8
# points. P1=[2, 10] P2=[2, 5] P3=[8, 4] P4=[5, 8] P5=[7,5] P6=[6, 4] P7=[1, 2]
# P8=[4, 9]. Perform the k-mean clustering with initial centroids as m1=P1
# =Cluster#1=C1 and m2=P4=cluster#2=C2, m3=P7 =Cluster#3=C3. Answer
# the following 1] Which cluster does P6 belong to? 2] What is the
# population of a cluster around m3? 3] What is the updated value of m1,
# m2, m3?





import math 

P = [(2,10),(2,5),(8,4),(5,8),(7,5),(6,4),(1,2),(4,9)]

m1=P[0]
m2=P[3]
m3=P[6]

c1,c2,c3=[],[],[]

for p in P:
    d1=math.dist(p,m1)
    d2=math.dist(p,m2)
    d3=math.dist(p,m3)
    
    if(d1<d2 and d1<d3):
        c1.append(p)
    elif(d2<d3 and d2<d1):
        c2.append(p)
    else:
        c3.append(p)  


def mean(cluster):
    return (sum(x for x,y in cluster)/len(cluster),sum(y for x,y in cluster)/len(cluster))  

m1_new=mean(c1)
m2_new=mean(c2)
m3_new=mean(c3)

print("\n centroid 1:",m1_new)
print("\n centroid 2:",m2_new)
print("\n centroid 3:",m3_new)

print("\n cluster 1 : ", c1)
print("\n cluster 2 : ", c2)
print("\n cluster 3 : ", c3)

P6=[6, 4]
if(P6 in c1):
    print(" p6 is in c1")
else:
     print("p6 is in c2")    
