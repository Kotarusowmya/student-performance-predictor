import pickle
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIFACTS_DIR = os.path.join(BASE_DIR, "src", "artifacts")

reg_model = pickle.load(open(os.path.join(ARTIFACTS_DIR, "reg_model.pkl"), "rb"))
clf_model = pickle.load(open(os.path.join(ARTIFACTS_DIR, "clf_model.pkl"), "rb"))
scaler = pickle.load(open(os.path.join(ARTIFACTS_DIR, "scaler.pkl"), "rb"))

def predict_performance(attendance, study_hours, internal_marks, previous_result):
    X = np.array([[attendance, study_hours, internal_marks, previous_result]])
    X_scaled = scaler.transform(X)

    score = reg_model.predict(X_scaled)[0]
    performance = clf_model.predict(X_scaled)[0]

    return round(score, 2), performance
