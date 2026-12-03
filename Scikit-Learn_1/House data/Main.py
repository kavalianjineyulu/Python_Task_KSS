# Importing required libraries
import numpy as np                  # For numerical operations
import pandas as pd                 # For handling datasets

# Loading dataset
dataset = pd.read_csv("kc_house_data.csv")   # Read CSV file
print(dataset.head())                        # Display first 5 rows

# Handle missing values (sqft_above has 2 missing values)
dataset = dataset.dropna()

# Selecting features (X) and target (y)
# Target: price (a continuous number -> this is a REGRESSION problem)
# 'id' and 'date' are not useful for prediction, so they are left out
X = dataset[['bedrooms','bathrooms','sqft_living','sqft_lot','floors',
             'waterfront','view','condition','grade','sqft_above',
             'sqft_basement','yr_built','yr_renovated','zipcode',
             'lat','long','sqft_living15','sqft_lot15']].values
y = dataset['price'].values

# Display shape of data
print('-'*80)
print(f'Shape of X is {X.shape}\nShape of y is {y.shape}')

# Splitting dataset into training and testing sets
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

print('-'*80)
print(f"Length of X_train: {len(X_train)}\nLength of X_test: {len(X_test)}")
print(f"Length of y_train: {len(y_train)}\nLength of y_test: {len(y_test)}")


# -----------------------------
# Feature Scaling
# -----------------------------
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()

# Fit on training data and transform
X_train = sc.fit_transform(X_train)

# Transform test data (important: do NOT fit again)
X_test = sc.transform(X_test)

# For SVR we also scale the target (prices are in the hundreds of thousands of dollars,
# SVR works badly on such large values)
sc_y = StandardScaler()
y_train_scaled = sc_y.fit_transform(y_train.reshape(-1, 1)).ravel()


# Metrics used for regression, shown as percentages (like accuracy in the Iris code)
from sklearn.metrics import r2_score, mean_absolute_percentage_error

def evaluate(y_true, y_predicted):
    r2 = r2_score(y_true, y_predicted)
    mape = mean_absolute_percentage_error(y_true, y_predicted)
    print('\n'+'-'*20+'Score on the Test set'+'-'*20)
    print("Accuracy (R2 score)  : {:.0%}".format(r2))
    print("Average error (MAPE) : {:.0%}".format(mape))


# ============================================================
# 1. Linear Regression
# ============================================================
# Fits a straight line (plane) through the data:
# price = b0 + b1*x1 + b2*x2 + ...

from sklearn.linear_model import LinearRegression
regressor = LinearRegression()
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
evaluate(y_test, y_pred)


# ============================================================
# 2. Ridge Regression
# ============================================================
# Linear Regression + L2 penalty. The penalty shrinks large coefficients,
# which reduces overfitting.

from sklearn.linear_model import Ridge
regressor = Ridge(alpha=1.0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
evaluate(y_test, y_pred)


# ============================================================
# 3. K-Nearest Neighbors (KNN) Regressor
# ============================================================
# Predicts the price of a house as the average price of the
# K most similar houses (nearest in feature space).

from sklearn.neighbors import KNeighborsRegressor
regressor = KNeighborsRegressor(n_neighbors=5)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
evaluate(y_test, y_pred)


# ============================================================
# 4. Support Vector Regression (SVR)
# ============================================================
# SVR tries to fit a function so that most points lie within a margin (epsilon)
# of the prediction. Uses scaled target, then converts back to real prices.

from sklearn.svm import SVR
regressor = SVR(kernel='rbf', C=3)
print(regressor)

regressor.fit(X_train, y_train_scaled)
y_pred = sc_y.inverse_transform(regressor.predict(X_test).reshape(-1, 1)).ravel()
evaluate(y_test, y_pred)


# ============================================================
# 5. Decision Tree Regressor
# ============================================================
# Splits data into branches based on feature values; each leaf
# gives the average price of the houses that fall in it.

from sklearn.tree import DecisionTreeRegressor
regressor = DecisionTreeRegressor(random_state=0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
evaluate(y_test, y_pred)


# ============================================================
# 6. Random Forest Regressor
# ============================================================
# Builds many decision trees and averages their predictions.
# More accurate and less prone to overfitting than one tree.

from sklearn.ensemble import RandomForestRegressor
regressor = RandomForestRegressor(n_estimators=100, random_state=0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
evaluate(y_test, y_pred)


# ============================================================
# 7. Gradient Boosting Regressor
# ============================================================
# Builds trees one after another; each new tree tries to correct
# the errors made by the previous trees.

from sklearn.ensemble import GradientBoostingRegressor
regressor = GradientBoostingRegressor(n_estimators=200, random_state=0)
print(regressor)

regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
evaluate(y_test, y_pred)
