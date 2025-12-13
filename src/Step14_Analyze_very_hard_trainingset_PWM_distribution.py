import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('very_hard_training_set.csv')

pos_scores = df[df['label'] == 1]['PWM_Score']
neg_scores = df[df['label'] == 0]['PWM_Score']
plt.figure(figsize=(10, 6))

# Using the same colors as before for consistency
sns.histplot(pos_scores, color='blue', label='Positive (Bound)', kde=True, stat="density", element="step", alpha=0.4)
sns.histplot(neg_scores, color='red', label='Negative (Unbound)', kde=True, stat="density", element="step", alpha=0.4)
plt.title('Distribution of PWM Scores: Positive vs Negative Examples (Very Hard Dataset)')
plt.xlabel('PWM Score')
plt.ylabel('Density')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('Figure_PWM_Distribution_Very_Hard.png')
plt.close()

print('done')