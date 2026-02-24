import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import os

# SAFE GRAPH OUTPUT FOLDER
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRAPH_DIR = os.path.join(BASE_DIR, "graphs_output")
os.makedirs(GRAPH_DIR, exist_ok=True)

data = pd.read_csv("data/student_data.csv")

X = data[['attendance', 'study_hours', 'internal_marks', 'previous_result']]
y = data['final_score']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = LinearRegression()
model.fit(X_scaled, y)
y_pred = model.predict(X_scaled)

plt.figure()
plt.scatter(data['attendance'], y)
plt.xlabel("Attendance")
plt.ylabel("Final Score")
plt.title("Attendance vs Final Score")
plt.savefig(os.path.join(GRAPH_DIR, "attendance_vs_score.png"))
plt.close()

plt.figure()
plt.scatter(data['study_hours'], y)
plt.xlabel("Study Hours")
plt.ylabel("Final Score")
plt.title("Study Hours vs Final Score")
plt.savefig(os.path.join(GRAPH_DIR, "studyhours_vs_score.png"))
plt.close()

plt.figure()
plt.scatter(y, y_pred)
plt.xlabel("Actual Score")
plt.ylabel("Predicted Score")
plt.title("Actual vs Predicted Score")
plt.savefig(os.path.join(GRAPH_DIR, "actual_vs_predicted.png"))
plt.close()

plt.figure()
data['performance'].value_counts().plot(kind='bar')
plt.xlabel("Performance Level")
plt.ylabel("Number of Students")
plt.title("Performance Distribution")
plt.savefig(os.path.join(GRAPH_DIR, "performance_distribution.png"))
plt.close()

print("Graphs generated successfully")
