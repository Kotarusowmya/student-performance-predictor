import pandas as pd
import random

data = []

for _ in range(1000):
    attendance = random.randint(40, 100)
    study_hours = random.randint(1, 8)
    internal_marks = random.randint(35, 100)
    previous_result = random.randint(35, 100)

    final_score = int(
        0.3 * attendance +
        0.2 * study_hours * 10 +
        0.3 * internal_marks +
        0.2 * previous_result
    )

    if final_score >= 75:
        performance = "High"
    elif final_score >= 55:
        performance = "Medium"
    else:
        performance = "Low"

    data.append([
        attendance, study_hours, internal_marks,
        previous_result, final_score, performance
    ])

df = pd.DataFrame(data, columns=[
    "attendance", "study_hours", "internal_marks",
    "previous_result", "final_score", "performance"
])

df.to_csv("data/student_data.csv", index=False)
print("1000 student records created successfully")
