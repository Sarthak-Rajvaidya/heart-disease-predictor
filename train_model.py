import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier

# Load Dataset
df = pd.read_csv("heart.csv")

print("Dataset Loaded Successfully")
print(df.head())

# Encode Categorical Columns
label_encoder = LabelEncoder()

categorical_cols = [
    'Sex',
    'ChestPainType',
    'RestingECG',
    'ExerciseAngina',
    'ST_Slope'
]

for col in categorical_cols:
    df[col] = label_encoder.fit_transform(df[col])

# Features and Target
X = df.drop("HeartDisease", axis=1)
y = df["HeartDisease"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create Models Folder
os.makedirs("models", exist_ok=True)

# Models
models = {
    "LogisticRegression": LogisticRegression(max_iter=1000),
    "DecisionTree": DecisionTreeClassifier(),
    "RandomForest": RandomForestClassifier(),
    "SVM": SVC(),
    "NaiveBayes": GaussianNB(),
    "KNN": KNeighborsClassifier()
}

print("\nTraining Models...\n")

for name, model in models.items():

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    acc = accuracy_score(y_test, pred)

    print(f"{name} Accuracy: {acc:.4f}")

    joblib.dump(model, f"models/{name}.pkl")

print("\nAll Models Saved Successfully!")