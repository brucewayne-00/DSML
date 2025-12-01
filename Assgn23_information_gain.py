import math


data = [
    [1,3,0,0,"no"],
    [1,3,0,1,"no"],
    [2,3,0,0,"yes"],
    [3,2,0,0,"yes"],
    [3,1,1,0,"yes"],
    [3,1,1,1,"no"],
    [2,1,1,1,"yes"],
    [1,2,0,0,"no"],
    [1,1,1,0,"yes"],
    [3,2,1,0,"yes"],
    [1,2,1,1,"yes"],
    [2,2,0,1,"yes"],
    [2,3,1,0,"yes"],
    [3,2,0,1,"no"]
]
attributes = ["age","income","married","health"]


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
