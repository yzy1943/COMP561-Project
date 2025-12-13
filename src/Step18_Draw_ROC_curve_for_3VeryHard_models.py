import pandas as pd
import matplotlib.pyplot as plt
import pickle
from sklearn.metrics import roc_curve, auc

# Load Test Data
test_df = pd.read_csv('very_hard_testing_set_20.csv')
y_test = test_df['label']

with open('very_hard_model_one_ShapeOnly', 'rb') as f:
    clf1 = pickle.load(f)
X1 = test_df.drop(columns=['PWM_Score', 'label'])
y1_prob = clf1.predict_proba(X1)[:, 1]
fpr1, tpr1, _ = roc_curve(y_test, y1_prob)
auc1 = auc(fpr1, tpr1)

with open('very_hard_model_two_PWMOnly', 'rb') as f:
    clf2 = pickle.load(f)
X2 = test_df[['PWM_Score']]
y2_prob = clf2.predict_proba(X2)[:, 1]
fpr2, tpr2, _ = roc_curve(y_test, y2_prob)
auc2 = auc(fpr2, tpr2)

with open('very_hard_model_three_ShapeAndPWM', 'rb') as f:
    clf3 = pickle.load(f)
X3 = test_df.drop(columns=['label'])
y3_prob = clf3.predict_proba(X3)[:, 1]
fpr3, tpr3, _ = roc_curve(y_test, y3_prob)
auc3 = auc(fpr3, tpr3)


plt.figure(figsize=(8, 6))
plt.plot(fpr1, tpr1, color='blue', lw=2, label=f'Shape Only (AUC = {auc1:.2f})')
plt.plot(fpr2, tpr2, color='green', lw=2, label=f'PWM Only (AUC = {auc2:.2f})')
plt.plot(fpr3, tpr3, color='red', lw=2, label=f'Combined (AUC = {auc3:.2f})')

plt.plot([0, 1], [0, 1], color='gray', lw=1, linestyle='--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('ROC Curves (Very Hard Dataset)')
plt.legend(loc="lower right")
plt.grid(True, alpha=0.3)
plt.savefig('Figure6_ROC_Curves_Very_Hard.png')
plt.close()

print('done')