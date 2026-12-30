
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset
df = pd.read_csv(
    "farmer_friendly_crop_dataset_illustrative.csv"
)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# 2. Remove duplicate records
df = df.drop_duplicates()

print("Dataset after removing duplicates:", df.shape)

# 3. Select input features
X = df[
    [
        "location",
        "soil_type",
        "season",
        "water_availability"
    ]
]

# 4. Select target column
y = df["crop"]

# 5. Encode categorical features
preprocessor = ColumnTransformer(
    transformers=[
        (
            "encoder",
            OneHotEncoder(handle_unknown="ignore"),
            [
                "location",
                "soil_type",
                "season",
                "water_availability"
            ]
        )
    ]
)

# 6. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 7. Define classification algorithms
models = {
    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}

# 8. Train and evaluate models
best_model = None
best_accuracy = -1
best_model_name = ""

for name, classifier in models.items():

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", classifier)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n----------------------------")
    print("Model:", name)
    print("Accuracy:", accuracy)
    print("----------------------------")

    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = pipeline
        best_model_name = name

# 9. Save the best model
with open("model.pkl", "wb") as file:
    pickle.dump(best_model, file)

# 10. Display final results
print("\n========== FINAL RESULTS ==========")
print("Best Model:", best_model_name)
print("Accuracy:", round(best_accuracy * 100, 2), "%")
print("Model saved as model.pkl")
