import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_data(csv_path):
    # Read dataset
    data = pd.read_csv(csv_path)

    # Input features
    X = data[['attendance', 'study_hours', 'internal_marks', 'previous_result']]

    # Targets
    y_reg = data['final_score']
    y_clf = data['performance']

    # Scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y_reg, y_clf, scaler
