
# Import the libraries
from random import randint
from sklearn.linear_model import LinearRegression

# Create range limit and training set count
TRAIN_SET_LIMIT = 1000
TRAIN_SET_COUNT = 100

# Create empty lists for input and output
TRAIN_INPUT = []
TRAIN_OUTPUT = []

# Generate random training data
for i in range(TRAIN_SET_COUNT):
    a = randint(0, TRAIN_SET_LIMIT)
    b = randint(0, TRAIN_SET_LIMIT)
    c = randint(0, TRAIN_SET_LIMIT)

    # Create a linear function for output
    op = (10 * a) + (2 * b) + (3 * c)

    TRAIN_INPUT.append([a, b, c])
    TRAIN_OUTPUT.append(op)

# Create Linear Regression model
predictor = LinearRegression(n_jobs=-1)

# Train the model
predictor.fit(X=TRAIN_INPUT, y=TRAIN_OUTPUT)

# Create testing data
X_TEST = [[10, 20, 30]]

# Predict the output
outcome = predictor.predict(X=X_TEST)

# Get estimated coefficients
coefficients = predictor.coef_

# Print results
print("Outcome:", outcome)
print("Coefficients:", coefficients)
