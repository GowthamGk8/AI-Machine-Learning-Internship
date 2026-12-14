
# Machine Learning Prediction Demo
# Predict student marks based on study hours

from sklearn.linear_model import LinearRegression

# Training data
# Study hours
X = [[1], [2], [3], [4], [5], [6]]

# Student marks
y = [20, 30, 40, 50, 60, 70]

# Create ML model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Predict marks for a student studying 7 hours
predicted_marks = model.predict([[7]])

print("Machine Learning Prediction Demo")
print("---------------------------------")
print("Study Hours: 7")
print("Predicted Marks:", round(predicted_marks[0], 2))
