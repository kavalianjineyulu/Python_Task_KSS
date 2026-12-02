
# Import the libraries
from random import randint
from sklearn.linear_model import LinearRegression

# Create range limit and training set count
TRAIN_SET_LIMIT = 1000
TRAIN_SET_COUNT = 100

# Create empty lists
TRAIN_INPUT = []
TRAIN_OUTPUT = []

# Generate random training data
for i in range(TRAIN_SET_COUNT):
    a = randint(0, TRAIN_SET_LIMIT)
    b = randint(0, TRAIN_SET_LIMIT)
    c = randint(0, TRAIN_SET_LIMIT)
    d = randint(0, TRAIN_SET_LIMIT)

    # Create the equation
    op = (7 * a) + (3 * b) + (4 * c) + (9 * d)

    TRAIN_INPUT.append([a, b, c, d])
    TRAIN_OUTPUT.append(op)

# Create Linear Regression model
predictor = LinearRegression(n_jobs=-1)

# Train the model
predictor.fit(X=TRAIN_INPUT, y=TRAIN_OUTPUT)

# Create testing data
X_TEST = [[10, 20, 30, 40]]

# Predict output
outcome = predictor.predict(X=X_TEST)

# Get coefficients
coefficients = predictor.coef_

# Print results
print("Outcome:", outcome)
print("Coefficients:", coefficients)
