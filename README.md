# Mental Health Prediction Model

A machine learning-powered web application that provides clinical lifestyle analysis and mental health predictions based on user input data. This application uses a Random Forest classifier trained on mental health data to diagnose conditions and provide personalized treatment recommendations.

## 🎯 Features

- **AI-Powered Diagnosis**: Predicts mental health conditions (Normal, Anxiety, Depression, Burnout)
- **Clinical Analysis**: Provides severity levels and treatment recommendations
- **User-Friendly Dashboard**: Beautiful, responsive web interface with smooth animations
- **Comprehensive Input**: Captures 17 different lifestyle and mental health metrics
- **Decision Support System**: Maps diagnoses to clinical treatment guidelines

## 📊 Mental Health Conditions

The model can identify and provide guidance for:

- **Normal**: Maintain current lifestyle with regular exercise and social interaction
- **Anxiety**: Cognitive Behavioral Therapy (CBT), deep breathing, and sleep schedules
- **Depression**: Professional psychiatry and therapy consultation
- **Burnout**: Work boundaries, recovery prioritization, and stress-reducing activities

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- Flask
- Pandas
- Scikit-learn
- Joblib

### Installation

1. Clone the repository:
```bash
git clone https://github.com/tamas2006/mental_health_prediction_model.git
cd mental_health_prediction_model
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://localhost:5000
```

## 📋 Input Parameters

The dashboard collects the following information:

### Basic Information
- **Age**: User's age
- **Gender**: Male, Female, or Non-binary
- **Occupation**: Student or Working Professional

### Lifestyle Metrics
- **Sleep Hours**: Daily sleep duration
- **Sleep Quality**: Quality rating (1-10)
- **Physical Activity**: Days per week
- **Social Media Hours**: Daily usage

### Mental Health Matrices (1-10 scale)
- **Stress Level**: Current stress level
- **Anxiety Score**: Anxiety rating
- **Depression Score**: Depression rating
- **Academic/Work Pressure**: Pressure level
- **Concentration Level**: Ability to concentrate
- **Social Support**: Quality of social connections
- **Mood Score**: Overall mood
- **Work-Life Balance**: Balance rating

## 🤖 Model Details

### Architecture
- **Algorithm**: Random Forest Classifier
- **Training Test Split**: 80-20
- **Features**: 17 input features (after one-hot encoding of categorical variables)
- **Categorical Features**: Gender (Male, Non-binary), Occupation (Student, Professional)

### Model File
- **File**: `mental_health_model.pkl`
- **Format**: Scikit-learn joblib pickle
- **Size**: Compact binary format for efficient loading

### Training Process
The model is trained on the mental health prediction dataset with:
- Data preprocessing and missing value handling (median imputation)
- One-hot encoding for categorical variables
- Hyperparameter optimization
- Cross-validation for robust predictions

See `mental_health_prediction.ipynb` for detailed training pipeline.

## 📁 Project Structure

```
mental_health_prediction_model/
├── app.py                           # Flask application
├── mental_health_prediction.ipynb    # Model training notebook
├── mental_health_model.pkl           # Trained model
├── requirements.txt                  # Python dependencies
├── templates/
│   ├── landing.html                 # Landing page
│   └── index.html                    # Dashboard page
└── README.md                         # This file
```

## 🎨 Technology Stack

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, Tailwind CSS, Magic UI
- **ML Framework**: Scikit-learn
- **Data Processing**: Pandas, NumPy
- **Model Serialization**: Joblib
- **Deployment**: Gunicorn-ready

## 📈 How It Works

1. **User Input**: User fills out the comprehensive health questionnaire
2. **Data Processing**: Form data is captured and converted to a pandas DataFrame
3. **Feature Alignment**: Input features are aligned with model's feature_names_in_
4. **Prediction**: Random Forest model predicts the mental health condition
5. **Clinical Mapping**: Diagnosis is mapped to severity level and treatment recommendations
6. **Results Display**: Clinical analysis results are displayed with animations

## 🔧 Configuration

### Flask Settings
- Debug mode is enabled by default
- Default host: localhost
- Default port: 5000

To run on a different configuration:
```python
app.run(host='0.0.0.0', port=8000, debug=False)
```

### Gunicorn Deployment
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## ⚠️ Important Disclaimer

**This application is for educational and decision-support purposes only.** It is NOT a substitute for professional medical diagnosis or treatment. Always consult with licensed healthcare professionals for:
- Accurate mental health diagnosis
- Personalized treatment plans
- Mental health emergencies

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests
- Improve documentation

## 🔗 Connect

- **LinkedIn**: [Tamas Ingle](https://www.linkedin.com/in/tamas-ingle-52a708327/)
- **GitHub**: [@tamas2006](https://github.com/tamas2006)
- **Instagram**: [@tamas_ai](https://www.instagram.com/tamas_ai/)

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with Flask and Scikit-learn
- UI powered by Tailwind CSS and Magic UI
- Mental health data processing with Pandas and NumPy

---

**Last Updated**: June 2026

For more information or questions, please open an issue on GitHub or contact through the social links above.
