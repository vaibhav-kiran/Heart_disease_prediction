import matplotlib.pyplot as plt
import numpy as np̦
from  sklearn.linear_model import LogisticRegression
import pandas as pd
from sklearn.model_selection import train_test_split



# LOAD 
dataset = pd.read_csv('heart.csv')

# READ PARAMETERS   
head = dataset.head(0)


# DEFINE X AND Y 

X = dataset.drop('num', axis=1)
y = dataset['num']

#  visualize the data 
dataset.plot(kind='scatter', x = 'cp', y = 'trestbps')
plt.show()


# select parameters for the model

X = dataset.drop('num', axis=1)
y = dataset['num']


# train test split
X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.2, random_state=42)


# import the model 
model = LogisticRegression()

# fit the model 
model.fit(X_train, y_train)


# compare the train test scores 

trainscore = model.score(X_train, y_train)
testscore = model.score(X_test, y_test)


print('Train:', trainscore)
print('Test:', testscore)