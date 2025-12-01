TP=90 
TN=9560
FP=140
FN=210

Accuracy=(TP+TN)/(TP+TN+FN+FP)
Error_rate=1-Accuracy
Precision=TP/(TP+FP)
Recall=TP/(TP+FN)

print("Accuracy   : ",Accuracy*100 ,"%")
print("error rate : ",Error_rate*100,"%")
print("precision  : ",Precision)
print("recall     : ",Recall)