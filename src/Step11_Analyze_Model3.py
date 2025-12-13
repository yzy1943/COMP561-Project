import pandas as pd
import pickle
from sklearn.metrics import accuracy_score, confusion_matrix, roc_auc_score, precision_score, recall_score, f1_score

df = pd.read_csv('testing_set_Shape&PWM.csv')
X = df[['PWM_Score']]
y = df['label']

f = open('random forest model three PWMOnly', 'rb')
clf = pickle.load(f)
f.close()

pred = clf.predict(X)
prob = clf.predict_proba(X)[:, 1]

tn, fp, fn, tp = confusion_matrix(y, pred).ravel()
acc = accuracy_score(y, pred)
prec = precision_score(y, pred)
rec = recall_score(y, pred)
f1 = f1_score(y, pred)
auc = roc_auc_score(y, prob)
correct = tp + tn

sensitivity = tp / (tp + fn)
specificity = tn / (tn + fp)

print(f"Total Correct: {correct}")
print(f"True Positive: {tp}")
print(f"False Positive: {fp}")
print(f"True Negative: {tn}")
print(f"False Negative: {fn}")
print(f"Accuracy: {acc}")
print(f"Precision: {prec}")
print(f"Recall: {rec}")
print(f"F1 Score: {f1}")
print(f"AUC: {auc}")
print(f"Sensitivity: {sensitivity}")
print(f"Specificity: {specificity}")

wrong = df[y != pred].copy()
wrong['Predicted_Label'] = pred[y != pred]
wrong.to_csv('Step8b_Question_model_three_got_wrong.csv', index=False)

print('done')