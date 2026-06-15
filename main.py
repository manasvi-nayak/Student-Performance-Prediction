import joblib

model = joblib.load("models/student_model.pkl")

sample_data = [
    0,  # school
    0,  # sex
    17, # age
    1,  # address
    0,  # famsize
    1,  # Pstatus
    4,  # Medu
    4,  # Fedu
    0,  # Mjob
    0,  # Fjob
    0,  # reason
    0,  # guardian
    1,  # traveltime
    2,  # studytime
    0,  # failures
    0,  # schoolsup
    1,  # famsup
    0,  # paid
    1,  # activities
    1,  # nursery
    1,  # higher
    1,  # internet
    0,  # romantic
    4,  # famrel
    3,  # freetime
    3,  # goout
    1,  # Dalc
    1,  # Walc
    5,  # health
    2,  # absences
    12, # G1
    13  # G2
]

prediction = model.predict([sample_data])

print("Predicted Final Grade (G3):", prediction[0])