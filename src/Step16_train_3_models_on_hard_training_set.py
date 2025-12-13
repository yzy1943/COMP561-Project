import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

df = pd.read_csv('very_hard_training_set_80.csv')

X1 = df.drop(columns=['PWM_Score', 'label'])
y1 = df['label']
clf1 = RandomForestClassifier(n_estimators=100)
clf1.fit(X1, y1)

with open('very_hard_model_one_ShapeOnly', 'wb') as f:
    pickle.dump(clf1, f)

X2 = df[['PWM_Score']]
y2 = df['label']

clf2 = RandomForestClassifier(n_estimators=100)
clf2.fit(X2, y2)
with open('very_hard_model_two_PWMOnly', 'wb') as f:
    pickle.dump(clf2, f)

X3 = df.drop(columns=['label'])
y3 = df['label']
clf3 = RandomForestClassifier(n_estimators=100)
clf3.fit(X3, y3)
with open('very_hard_model_three_ShapeAndPWM', 'wb') as f:
    pickle.dump(clf3, f)
print('done')