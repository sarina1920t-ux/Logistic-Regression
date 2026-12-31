import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from pathlib import Path
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report

BASE_DIR = Path(__file__).parent
df = pd.read_csv(BASE_DIR / "Diabetes.csv")
print(df.head())

print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())
print()

print(df["Outcome"].value_counts())

plt.figure(figsize=(6, 6))
sns.countplot(x="Outcome", data=df)
plt.title("Diabetes Outcome Count")
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(), annot=True)
plt.title("Correlation Heatmap")
plt.show()

# Separate features and target
x = df.drop("Outcome", axis=1)
y = df["Outcome"]


# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)


# Train the Logistic Regression model
model = linear_model.LogisticRegression(max_iter=1000)
fitted = model.fit(X_train, y_train)

# Make predictions
pred = model.predict(X_test)


# Count the number of incorrect predictions
new_y = np.array(y_test)
x = new_y - pred

wrong = 0
for i in x:
    if i != 0:
        wrong += 1

print("Number of incorrect predictions:", wrong)
accuracy = accuracy_score(y_test, pred)

print("accuracy:", accuracy)

cm = confusion_matrix(y_test, pred)
print(cm)

print(classification_report(y_test, pred))
