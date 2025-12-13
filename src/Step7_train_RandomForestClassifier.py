import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

df1 = pd.read_csv('training_set_ShapeOnly.csv')
X1 = df1.iloc[:, :-1]
y1 = df1.iloc[:, -1]
clf1 = RandomForestClassifier(n_estimators=100)
clf1.fit(X1, y1)
f1 = open('random forest model_one_ShapeOnly', 'wb')
pickle.dump(clf1, f1)
f1.close()
df2 = pd.read_csv('training_set_Shape&PWM.csv')
X2 = df2.iloc[:, :-1]
y2 = df2.iloc[:, -1]
clf2 = RandomForestClassifier(n_estimators=100)
clf2.fit(X2, y2)
f2 = open('random forest model two Shape&PWM', 'wb')
pickle.dump(clf2, f2)
f2.close()

print('done')