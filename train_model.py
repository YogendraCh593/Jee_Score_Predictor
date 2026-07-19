import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

df = pd.read_excel("JEE_Score_Dataset_400.xlsx")

X = df.drop("JEE_Score", axis=1)
y = df["JEE_Score"]

numeric_features = [
    "Study_Hours",
    "Practice_Hours",
    "PYQs_Solved",
    "Attendance_Percent",
    "Mock_Test_Average"
]

categorical_features = [
    "Materials_Used"
]

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median"))
    ]
)

categorical_transformer = Pipeline(
    steps=[
        (
            "encoder",
            OneHotEncoder(handle_unknown="ignore")
        )
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regressor", LinearRegression())
    ]
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

r2 = r2_score(y_test, predictions)
mae = mean_absolute_error(y_test, predictions)

print("=" * 50)
print("MODEL TRAINED SUCCESSFULLY")
print("=" * 50)

print(f"R² Score              : {r2:.4f}")
print(f"Mean Absolute Error   : {mae:.2f}")

with open("jee_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel saved as jee_model.pkl")

sample = pd.DataFrame(
    {
        "Study_Hours": [8],
        "Practice_Hours": [5],
        "PYQs_Solved": [180],
        "Attendance_Percent": [92],
        "Materials_Used": ["Everything"],
        "Mock_Test_Average": [210]
    }
)

predicted_score = model.predict(sample)

print("\nSample Prediction")
print("----------------------------")
print(f"Predicted JEE Score : {predicted_score[0]:.2f}")