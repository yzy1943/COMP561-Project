import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

cv_folds = 5
df_train = pd.read_csv('training_set_Shape&PWM.csv')
df_test = pd.read_csv('testing_set_Shape&PWM.csv')
df_full = pd.concat([df_train, df_test])

# Select only PWM_Score for X
X = df_full[['PWM_Score']]
y = df_full.iloc[:, -1]

clf = RandomForestClassifier(n_estimators=100, n_jobs=-1)
scores = cross_val_score(clf, X, y, cv=cv_folds, scoring='accuracy')

print(f"   Scores: {scores}")
print(f"   Mean: {scores.mean():.4f} (+/- {scores.std():.4f})")
print("done")