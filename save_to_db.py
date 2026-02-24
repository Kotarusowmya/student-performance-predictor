from db_config import get_connection

def save_prediction(data, prediction, performance):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO predictions
    (student_name, education_level, program, course,
     attendance, study_hours, internal_marks,
     previous_score, predicted_score, performance)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        data['student_name'],
        data['education_level'],
        data['program'],
        data['course'],
        float(data['attendance']),
        float(data['study_hours']),
        float(data['internal_marks']),
        float(data['previous_score']),
        float(prediction),
        performance
    )

    cursor.execute(query, values)
    print("Inserted into DB successfully")
    conn.commit()
    cursor.close()
    conn.close()
