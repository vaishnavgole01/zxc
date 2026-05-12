from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import numpy as np

np.random.seed(42)

X = np.random.randint(18, 60, (400, 2))
y = np.random.randint(0, 2, 400)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=1
)

model = LogisticRegression()
model.fit(X_train, y_train)

print("Model trained successfully")
