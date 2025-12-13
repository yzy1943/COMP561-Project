import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

df = pd.read_csv('training_set_Shape&PWM.csv')
X = df[['PWM_Score']]
y = df['label']

clf = RandomForestClassifier(n_estimators=100)
clf.fit(X, y)

f = open('random forest model three PWMOnly', 'wb')
pickle.dump(clf, f)
f.close()

print('done')