import pandas as pd
from sklearn.model_selection import train_test_split


df = pd.read_csv('very_hard_training_set.csv')
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
train_df.to_csv('very_hard_training_set_80.csv', index=False)
test_df.to_csv('very_hard_testing_set_20.csv', index=False)

print(f"done")