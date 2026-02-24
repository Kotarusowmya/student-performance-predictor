from flask import Flask, render_template, request, session, redirect, url_for, Response
from src.prediction import predict_performance
from save_to_db import save_prediction
from db_config import get_connection
from io import StringIO
import csv

app = Flask(__name__)

# 🔐 Strong Secret Key (Change this before deploy)
app.secret_key = "Sowmya_StudentPrediction_2026_SecureKey!"


# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- PREDICTION ----------------
@app.route("/predict", methods=["POST"])
def predict():
    student_name = request.form["student_name"]
    education_level = request.form["education_level"]
    program = request.form["program"]
    course = request.form["course"]

    attendance = float(request.form["attendance"])
    study_hours = float(request.form["study_hours"])
    internal_marks = float(request.form["internal_marks"])
    previous_score = float(request.form["previous_score"])

    score, performance = predict_performance(
        attendance, study_hours, internal_marks, previous_score
    )

    form_data = {
        "student_name": student_name,
        "education_level": education_level,
        "program": program,
        "course": course,
        "attendance": attendance,
        "study_hours": study_hours,
        "internal_marks": internal_marks,
        "previous_score": previous_score
    }

    save_prediction(form_data, score, performance)

    suggestions = []
    if attendance < 75:
        suggestions.append("Improve attendance.")
    if study_hours < 3:
        suggestions.append("Increase daily study hours.")
    if internal_marks < 60:
        suggestions.append("Focus on internal assessments.")
    if previous_score < 60:
        suggestions.append("Revise core concepts.")
    if not suggestions:
        suggestions.append("Excellent academic performance.")

    explanation = []
    if attendance < 75:
        explanation.append("Low attendance affected the prediction.")
    if study_hours < 3:
        explanation.append("Low study hours reduced the score.")
    if internal_marks < 60:
        explanation.append("Internal marks had a negative impact.")
    if previous_score < 60:
        explanation.append("Previous academic performance influenced the result.")
    if not explanation:
        explanation.append("All academic parameters are strong.")

    return render_template(
        "result.html",
        score=score,
        performance=performance,
        student_name=student_name,
        education_level=education_level,
        program=program,
        course=course,
        suggestions=suggestions,
        explanation=explanation
    )


# ---------------- ADMIN LOGIN ----------------
@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect(url_for("admin"))
        else:
            return render_template("admin_login.html", error="Invalid Credentials")

    return render_template("admin_login.html")


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("admin_login"))


# ---------------- ADMIN DASHBOARD ----------------
@app.route("/admin")
def admin():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    search = request.args.get("search", "")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT
            id,
            student_name,
            education_level,
            program,
            course,
            attendance,
            study_hours,
            internal_marks,
            previous_score,
            predicted_score,
            performance,
            created_at
        FROM predictions
        WHERE student_name LIKE %s
        ORDER BY id DESC
    """

    cursor.execute(query, ('%' + search + '%',))
    rows = cursor.fetchall()

    total_students = len(rows)
    high = medium = low = 0

    for r in rows:
        level = str(r[10]).strip().lower()
        if level == "high":
            high += 1
        elif level == "medium":
            medium += 1
        elif level == "low":
            low += 1

    cursor.close()
    conn.close()

    return render_template(
        "admin.html",
        rows=rows,
        search=search,
        total_students=total_students,
        high=high,
        medium=medium,
        low=low
    )


# ---------------- CSV DOWNLOAD ----------------
@app.route("/download_csv")
def download_csv():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    search = request.args.get("search", "")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id, student_name, education_level, program, course,
            attendance, study_hours, internal_marks,
            previous_score, predicted_score, performance, created_at
        FROM predictions
        WHERE student_name LIKE %s
        ORDER BY id DESC
    """, ('%' + search + '%',))

    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID", "Student Name", "Education Level", "Program", "Course",
        "Attendance", "Study Hours", "Internal Marks", "Previous Score",
        "Predicted Score", "Performance", "Date"
    ])

    for r in rows:
        writer.writerow(r)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=student_predictions.csv"}
    )


# ---------------- DELETE ----------------
@app.route("/delete/<int:id>")
def delete(id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    search = request.args.get("search", "")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM predictions WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for("admin", search=search))


if __name__ == "__main__":
    app.run(debug=True)