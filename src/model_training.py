import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import joblib

# ---------------- Load Dataset ----------------
data = pd.read_csv("data/student_data.csv")


# Features and Target
X = data[["attendance", "study_hours", "internal_marks", "previous_result"]]
y = data["final_score"]

# ---------------- Train Test Split ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------- Train Model ----------------
model = LinearRegression()
model.fit(X_train, y_train)

# ---------------- Predictions ----------------
y_pred = model.predict(X_test)

# ---------------- Evaluation ----------------
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print("\n📊 Model Evaluation Results")
print("R2 Score:", r2)
print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("Accuracy Percentage:", round(r2 * 100, 2), "%")

# ---------------- Save Model ----------------
joblib.dump(model, "src/student_model.pkl")
print("\n✅ Model saved as student_model.pkl")
