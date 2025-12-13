import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

cv_folds = 5
model_names = ['Shape Only', 'Shape + PWM']
means = []
stds = []
print("Shape Only:")
df_train = pd.read_csv('training_set_ShapeOnly.csv')
df_test = pd.read_csv('testing_set_ShapeOnly.csv')
df_full = pd.concat([df_train, df_test])

X = df_full.iloc[:, :-1]
y = df_full.iloc[:, -1]

clf = RandomForestClassifier(n_estimators=100, n_jobs=-1)

scores1 = cross_val_score(clf, X, y, cv=cv_folds, scoring='accuracy')
print(f"   Scores: {scores1}")
print(f"   Mean: {scores1.mean():.4f} (+/- {scores1.std():.4f})")

means.append(scores1.mean())
stds.append(scores1.std())

print("Shape + PWM:")
df_train = pd.read_csv('training_set_Shape&PWM.csv')
df_test = pd.read_csv('testing_set_Shape&PWM.csv')
df_full = pd.concat([df_train, df_test])
X = df_full.iloc[:, :-1]
y = df_full.iloc[:, -1]
clf = RandomForestClassifier(n_estimators=100, n_jobs=-1)
scores2 = cross_val_score(clf, X, y, cv=cv_folds, scoring='accuracy')
print(f"   Scores: {scores2}")
print(f"   Mean: {scores2.mean():.4f} (+/- {scores2.std():.4f})")

means.append(scores2.mean())
stds.append(scores2.std())


plt.figure(figsize=(8, 6))

bars = plt.bar(model_names, means, yerr=stds, capsize=10, 
               color=['red', 'blue'], alpha=0.9, width=0.6)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.ylabel('Mean acccuracy')
plt.title('Model Robustness: 5-Fold Cross-Validation Comparison')
plt.ylim(0.7, 1.0)
for bar, mean, std in zip(bars, means, stds):
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, height + 0.01, 
             f'{mean:.4f}\n(±{std:.4f})', ha='center', va='bottom', fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig('Figure5_Cross_Validation.png')
plt.close()

print('done')