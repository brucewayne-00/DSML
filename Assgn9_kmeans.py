import math

# Points
P = [(0.1,0.6),(0.15,0.71),(0.08,0.9),(0.16,0.85),
     (0.2,0.3),(0.25,0.5),(0.24,0.1),(0.3,0.2)]

# Initial centroids
m1 = P[0]   # P1
m2 = P[7]   # P8

# Assign each point to nearest cluster
C1, C2 = [], []       
for p in P:
    d1 = math.dist(p, m1)
    d2 = math.dist(p, m2)
    (C1 if d1 < d2 else C2).append(p)

# Update centroids
m1_new = (sum(x for x,y in C1)/len(C1),  sum(y for x,y in C1)/len(C1))
m2_new = (sum(x for x,y in C2)/len(C2),  sum(y for x,y in C2)/len(C2))

print("Cluster 1:", C1)
print("Cluster 2:", C2)
print("\nUpdated m1:", m1_new)
print("Updated m2:", m2_new)

# Answer: Where is P6?
print("\nP6 belongs to:", "Cluster 1" if P[5] in C1 else "Cluster 2")
print("Population of cluster around m2:", len(C2))
