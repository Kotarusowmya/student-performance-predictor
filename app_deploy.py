from flask import Flask, render_template, request
from src.prediction import predict_performance

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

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

    return render_template(
        "result.html",
        score=score,
        performance=performance,
        student_name=student_name,
        education_level=education_level,
        program=program,
        course=course
    )

if __name__ == "__main__":
    app.run(debug=True)