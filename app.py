from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Load your model
model = joblib.load('mental_health_model.pkl')

@app.route('/', methods=['GET'])
def landing():
    """Landing page with smooth animations"""
    return render_template('landing.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    ai_diagnosis = None
    ai_severity = None
    ai_cure = None
    captured_data = None
    
    if request.method == 'POST':
        try:
            # 1. Capture data from form
            captured_data = {
                'age': int(request.form.get('age', 25)),
                'sleep_hours': float(request.form.get('sleep_hours', 7.0)),
                'sleep_quality': float(request.form.get('sleep_quality', 5.0)),
                'social_media_hours': float(request.form.get('social_media_hours', 2.0)),
                'academic_work_pressure': int(request.form.get('academic_work_pressure', 5)),
                'physical_activity_days': int(request.form.get('physical_activity_days', 3)),
                'stress_level': int(request.form.get('stress_level', 5)),
                'anxiety_score': int(request.form.get('anxiety_score', 5)),
                'depression_score': int(request.form.get('depression_score', 5)),
                'work_life_balance': int(request.form.get('work_life_balance', 5)),
                'mood_score': int(request.form.get('mood_score', 5)),
                'concentration_level': int(request.form.get('concentration_level', 5)),
                'social_support': int(request.form.get('social_support', 5)),
                'gender_Male': 1 if request.form.get('gender') == 'Male' else 0,
                'gender_Non-binary': 1 if request.form.get('gender') == 'Non-binary' else 0,
                'occupation_Student': 1 if request.form.get('occupation') == 'Student' else 0,
                'occupation_Working Professional': 1 if request.form.get('occupation') == 'Professional' else 0
            }

            # 2. Build the DataFrame
            user_df = pd.DataFrame(5.0, index=[0], columns=model.feature_names_in_)
            for col, val in captured_data.items():
                if col in user_df.columns:
                    user_df.at[0, col] = val
            
            # 3. Predict Diagnosis
            ai_diagnosis = model.predict(user_df)[0]
            
            # 4. Clinical Logic Map (Decision Support System)
            logic_map = {
                "Normal": {"severity": "None", "cure": "Maintain current lifestyle. Regular exercise and social interaction are key."},
                "Anxiety": {"severity": "Moderate", "cure": "Consider Cognitive Behavioral Therapy (CBT), deep breathing, and routine sleep schedules."},
                "Depression": {"severity": "High", "cure": "Consult a licensed psychiatrist and prioritize professional therapy."},
                "Burnout": {"severity": "Medium", "cure": "Set strict work boundaries, prioritize recovery, and engage in stress-reducing hobbies."}
            }
            
            # Fetch results
            results = logic_map.get(ai_diagnosis, {"severity": "N/A", "cure": "Consult a healthcare professional for a personalized assessment."})
            ai_severity = results['severity']
            ai_cure = results['cure']
            
        except Exception as e:
            ai_diagnosis = f"Error processing data: {e}"

    return render_template('index.html', 
                           diagnosis=ai_diagnosis, 
                           severity=ai_severity, 
                           cure=ai_cure, 
                           form_data=captured_data)

if __name__ == '__main__':
    app.run(debug=True)