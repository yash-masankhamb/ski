
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.semi_supervised import SelfTrainingClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# 1. Load dataset
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

# 2. Preprocessing
df.drop("customerID", axis=1, inplace=True)

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1})

X = df.drop("Churn", axis=1)
y = df["Churn"]

num_cols = X.select_dtypes(include=np.number).columns
cat_cols = X.select_dtypes(exclude=np.number).columns

preprocessor = ColumnTransformer([
    ("num", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]), num_cols),

    ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), cat_cols)
])

# 3. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Supervised Learning - Logistic Regression
supervised = Pipeline([
    ("prep", preprocessor),
    ("model", LogisticRegression(max_iter=1000))
])

supervised.fit(X_train, y_train)
pred1 = supervised.predict(X_test)

# 5. Semi-Supervised Learning - Self Training

# Hide 80% of training labels
rng = np.random.RandomState(42)
y_semi = y_train.to_numpy().copy()

unlabelled = rng.choice(
    len(y_semi), size=int(0.8 * len(y_semi)), replace=False
)

y_semi[unlabelled] = -1

# Preprocess training and testing data
X_train_new = preprocessor.fit_transform(X_train)
X_test_new = preprocessor.transform(X_test)

semi = SelfTrainingClassifier(
    estimator=LogisticRegression(max_iter=1000),
    criterion="k_best",
    k_best=100,
    max_iter=10
)

semi.fit(X_train_new, y_semi)
pred2 = semi.predict(X_test_new)

# 6. Ensemble Learning - Random Forest
ensemble = Pipeline([
    ("prep", preprocessor),
    ("model", RandomForestClassifier(n_estimators=100, random_state=42))
])

ensemble.fit(X_train, y_train)
pred3 = ensemble.predict(X_test)

# 7. Model Evaluation
models = {
    "Supervised": pred1,
    "Semi-Supervised": pred2,
    "Ensemble": pred3
}

results = []

for name, pred in models.items():
    results.append([
        name,
        accuracy_score(y_test, pred),
        precision_score(y_test, pred, zero_division=0),
        recall_score(y_test, pred, zero_division=0),
        f1_score(y_test, pred, zero_division=0)
    ])

# 8. Display comparison
result = pd.DataFrame(
    results,
    columns=["Model", "Accuracy", "Precision", "Recall", "F1 Score"]
)

print("\nMODEL COMPARISON")
print(result.round(3).to_string(index=False))

# 9. Performance graph
result.set_index("Model").plot(kind="bar", figsize=(9, 5))
plt.title("Model Performance Comparison")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.tight_layout()
plt.show()
