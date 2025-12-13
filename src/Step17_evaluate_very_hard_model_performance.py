import pandas as pd
import numpy as np
import pickle
from sklearn.metrics import accuracy_score, confusion_matrix, roc_auc_score, precision_score, recall_score, f1_score
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier


test_df = pd.read_csv('very_hard_testing_set_20.csv')
full_df = pd.read_csv('very_hard_training_set.csv')

def evaluate_model(model_name, clf, X_test, y_test, X_cv, y_cv):

    pred = clf.predict(X_test)
    prob = clf.predict_proba(X_test)[:, 1]

    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    acc = accuracy_score(y_test, pred)
    prec = precision_score(y_test, pred)
    rec = recall_score(y_test, pred)
    f1 = f1_score(y_test, pred)
    auc = roc_auc_score(y_test, prob)
    sensitivity = tp / (tp + fn)
    specificity = tn / (tn + fp)
    correct = tp + tn

    print(f"{model_name}:")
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


    clf_cv = RandomForestClassifier(n_estimators=100, n_jobs=-1)
    scores = cross_val_score(clf_cv, X_cv, y_cv, cv=5, scoring='accuracy')
    
    print("5-Cross-Validation:")
    print(f"   Scores: {scores}")
    print(f"   Mean: {scores.mean():.4f} (+/- {scores.std():.4f})")
    print("\n")

with open('very_hard_model_one_ShapeOnly', 'rb') as f:
    clf1 = pickle.load(f)
X1_test = test_df.drop(columns=['PWM_Score', 'label'])
y1_test = test_df['label']
X1_cv = full_df.drop(columns=['PWM_Score', 'label'])
y1_cv = full_df['label']
evaluate_model("ShapeOnly_model", clf1, X1_test, y1_test, X1_cv, y1_cv)

with open('very_hard_model_two_PWMOnly', 'rb') as f:
    clf2 = pickle.load(f)
X2_test = test_df[['PWM_Score']]
y2_test = test_df['label']
X2_cv = full_df[['PWM_Score']]
y2_cv = full_df['label']
evaluate_model("PWMOnly model", clf2, X2_test, y2_test, X2_cv, y2_cv)

with open('very_hard_model_three_ShapeAndPWM', 'rb') as f:
    clf3 = pickle.load(f)
X3_test = test_df.drop(columns=['label'])
y3_test = test_df['label']
X3_cv = full_df.drop(columns=['label'])
y3_cv = full_df['label']
evaluate_model("Shape+PWM model", clf3, X3_test, y3_test, X3_cv, y3_cv)

print('done')