# 17. Compute Accuracy, Error rate, Precision, Recall for following confusion
# matrix ( Use formula for each)

# True Positives (TPs): 1 False Positives (FPs): 1
# False Negatives (FNs): 8 True Negatives (TNs): 90


TP=1 
FP=1 
FN=8 
TN=90
Accuracy=(TP+TN)/(TP+TN+FN+FP)
Error_rate=(1-Accuracy)*100
Recall=TP/(TP+FN)
Precision=TP/(TP+FP)

print("Accuracy : ",Accuracy*100,"% ")
print("Error rate : ",Error_rate,"% ")
print("Recall : ",Recall)
print("Precision : ",Precision)
