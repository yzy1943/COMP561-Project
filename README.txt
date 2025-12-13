Predicting CTCF Binding Specificity based on DNA Shape

Course: COMP561 Final Project - Fall 2025
Student: Zhaoyuan Yang (ID: 261142185)


This project investigates whether DNA shape features alone can be used for TF binding sequence recognition, and whether shape features + PWM sequence readout can improve the prediction of CTCF binding sites. We constructed a Random Forest classifier trained on "Hard Negative" examples. Our results show that combining Shape features with PWM scores achieves 94.7% accuracy, significantly reducing False Negatives compared to shape-only models.

Project Structure

src/: Contains all Python processing scripts (Step 1 to Step 9).

data/: Processed training and testing datasets.


How to Run

The pipeline is designed to be run sequentially:

Data Generation: Run Step1 through Step5 to process raw genome data and generate the CSV datasets.

Training: Run Step7_train_models.py to train the Random Forests.

Testing: Run Step8 scripts to evaluate performance on the test set.

Analysis: Run Step10_cross_validation_with_figure.py to perform 5-fold cross-validation and generate the final accuracy figures.

Results:
   Shape-Only model Accuracy: 82.9%
   Combined (Shape+PWM) Accuracy: 94.7%
