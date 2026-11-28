# Lab 9 Artificial Intelligence Lab of our one and only sir Rasikh

Dataset: i used Titanic Dataset from (Kaggle)
Source: https://www.kaggle.com/datasets/yasserh/titanic-dataset
File: Titanic-Dataset.csv
Rows are 891 passengers and Columns are 12

## Prediction Target and Input Features

Prediction target: Survived if the passenger survived or not (0 = No, 1 = Yes).

Input features:
- Pclass ticket class (1 = 1st, 2 = 2nd, 3 = 3rd)
- Sex (male or female)
- Age ( age in years)
- SibSp (number of siblings or spouses aboard)
- Parch (number of parents or children aboard)
- Fare (passenger fare)
- Embarked : port of embarkation (C = Cherbourg, Q = Queenstown, S = Southampton)

Columns is not used as features: PassengerId (only an id number), Name, Ticket and Cabin (text values, not directly useful for prediction).

some values are missing and model is not trained as you said sir in module
