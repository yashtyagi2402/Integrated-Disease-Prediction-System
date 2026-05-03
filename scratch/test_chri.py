import urllib.request, json, math

payload_high = {
    'heart': {'age': 68, 'sex': 1, 'cp': 0, 'trestbps': 155, 'chol': 200, 'fbs': 1, 'restecg': 0, 'thalach': 150, 'exang': 0, 'oldpeak': 0.0, 'slope': 2, 'ca': 0, 'thal': 2},
    'diabetes': {'Pregnancies': 0, 'Glucose': 175, 'BloodPressure': 72, 'SkinThickness': 26, 'Insulin': 140, 'BMI': 32.1, 'DiabetesPedigreeFunction': 0.55, 'Age': 68},
    'stroke': {'gender': 'Male', 'age': 68, 'hypertension': 1, 'heart_disease': 0, 'ever_married': 'Yes', 'work_type': 'Private', 'Residence_type': 'Urban', 'avg_glucose_level': 175, 'bmi': 32.1, 'smoking_status': 'smokes'},
    'ckd': {'age': 68, 'bp': 155, 'sg': 1.020, 'al': 0, 'su': 0, 'rbc': 'normal', 'pc': 'normal', 'pcc': 'notpresent', 'ba': 'notpresent', 'bgr': 175, 'bu': 30, 'sc': 1.0, 'sod': 140, 'pot': 4.5, 'hemo': 15.0, 'pcv': 44, 'wc': 8000, 'rc': 5.0, 'htn': 'no', 'dm': 'no', 'cad': 'no', 'appet': 'good', 'pe': 'no', 'ane': 'no'}
}

payload_low = {
    'heart': {'age': 35, 'sex': 0, 'cp': 0, 'trestbps': 115, 'chol': 180, 'fbs': 0, 'restecg': 0, 'thalach': 170, 'exang': 0, 'oldpeak': 0.0, 'slope': 2, 'ca': 0, 'thal': 2},
    'diabetes': {'Pregnancies': 0, 'Glucose': 90, 'BloodPressure': 70, 'SkinThickness': 20, 'Insulin': 80, 'BMI': 22.0, 'DiabetesPedigreeFunction': 0.1, 'Age': 35},
    'stroke': {'gender': 'Female', 'age': 35, 'hypertension': 0, 'heart_disease': 0, 'ever_married': 'No', 'work_type': 'Private', 'Residence_type': 'Urban', 'avg_glucose_level': 90, 'bmi': 22.0, 'smoking_status': 'never smoked'},
    'ckd': {'age': 35, 'bp': 115, 'sg': 1.020, 'al': 0, 'su': 0, 'rbc': 'normal', 'pc': 'normal', 'pcc': 'notpresent', 'ba': 'notpresent', 'bgr': 90, 'bu': 25, 'sc': 0.8, 'sod': 140, 'pot': 4.5, 'hemo': 15.0, 'pcv': 44, 'wc': 7000, 'rc': 5.0, 'htn': 'no', 'dm': 'no', 'cad': 'no', 'appet': 'good', 'pe': 'no', 'ane': 'no'}
}

payload_moderate = {
    'heart': {'age': 52, 'sex': 1, 'cp': 0, 'trestbps': 135, 'chol': 220, 'fbs': 1, 'restecg': 0, 'thalach': 155, 'exang': 0, 'oldpeak': 0.0, 'slope': 2, 'ca': 0, 'thal': 2},
    'diabetes': {'Pregnancies': 0, 'Glucose': 130, 'BloodPressure': 72, 'SkinThickness': 22, 'Insulin': 100, 'BMI': 27.5, 'DiabetesPedigreeFunction': 0.3, 'Age': 52},
    'stroke': {'gender': 'Male', 'age': 52, 'hypertension': 1, 'heart_disease': 0, 'ever_married': 'Yes', 'work_type': 'Private', 'Residence_type': 'Urban', 'avg_glucose_level': 130, 'bmi': 27.5, 'smoking_status': 'formerly smoked'},
    'ckd': {'age': 52, 'bp': 135, 'sg': 1.020, 'al': 0, 'su': 0, 'rbc': 'normal', 'pc': 'normal', 'pcc': 'notpresent', 'ba': 'notpresent', 'bgr': 130, 'bu': 28, 'sc': 0.9, 'sod': 140, 'pot': 4.5, 'hemo': 15.0, 'pcv': 44, 'wc': 7500, 'rc': 5.0, 'htn': 'no', 'dm': 'no', 'cad': 'no', 'appet': 'good', 'pe': 'no', 'ane': 'no'}
}

def get_color(v):
    if v < 0.2: return "GREEN (Low)"
    elif v < 0.4: return "AMBER (Moderate)"
    elif v < 0.7: return "RED (High)"
    else: return "DARK RED (Critical)"

def get_bench(score):
    if score < 20: return "Low (0-20)"
    elif score < 40: return "Mod (20-40)"
    elif score < 70: return "High (40-70)"
    else: return "Crit (70+)"

def test(payload, label):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        'http://127.0.0.1:8000/predict/chri',
        data=data, headers={'Content-Type': 'application/json'}, method='POST'
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        r = json.loads(resp.read().decode())
        chri = r['chri_score']
        displayed = round(chri * 100)
        risk = r['risk_level']
        color = get_color(chri)
        bench = get_bench(displayed)
        color_key = color.split('(')[1].rstrip(')')
        bench_key = bench.split('(')[0].strip()
        match = "MATCH" if color_key.lower() == bench_key.lower() else "MISMATCH"

        print("=" * 55)
        print("PATIENT:", label)
        print("  Individual risks:")
        print("    heart   =", round(r['heart'], 3))
        print("    diabetes=", round(r['diabetes'], 3))
        print("    stroke  =", round(r['stroke'], 3))
        print("    ckd     =", round(r['ckd'], 3))
        print("  CHRI raw (0-1)  :", round(chri, 4))
        print("  Gauge display   :", displayed, "/ 100")
        print("  Backend risk    :", risk)
        print("  Gauge color     :", color)
        print("  Benchmark legend:", bench)
        print("  Color vs Legend :", match)
        print()

test(payload_high, "HIGH-RISK (68yr, glucose=175, smoker, HTN)")
test(payload_moderate, "MODERATE (52yr, glucose=130, ex-smoker, HTN)")
test(payload_low, "HEALTHY (35yr, glucose=90, non-smoker)")
