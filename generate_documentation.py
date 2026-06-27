from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from datetime import datetime

# Create PDF
doc = SimpleDocTemplate("Mental_Health_AI_Documentation.pdf", pagesize=letter,
                        rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)

# Container for PDF elements
elements = []

# Define styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=28,
    textColor=colors.HexColor('#1a1a1a'),
    spaceAfter=30,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

heading1_style = ParagraphStyle(
    'CustomHeading1',
    parent=styles['Heading1'],
    fontSize=18,
    textColor=colors.HexColor('#2563eb'),
    spaceAfter=12,
    spaceBefore=12,
    fontName='Helvetica-Bold'
)

heading2_style = ParagraphStyle(
    'CustomHeading2',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#1e40af'),
    spaceAfter=10,
    spaceBefore=10,
    fontName='Helvetica-Bold'
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['BodyText'],
    fontSize=10,
    alignment=TA_JUSTIFY,
    spaceAfter=10,
    leading=14
)

code_style = ParagraphStyle(
    'Code',
    parent=styles['Normal'],
    fontSize=8,
    fontName='Courier',
    textColor=colors.HexColor('#333333'),
    backColor=colors.HexColor('#f5f5f5'),
    leftIndent=20,
    rightIndent=20,
    spaceAfter=10,
    leading=10
)

# Title Page
elements.append(Spacer(1, 1.5*inch))
elements.append(Paragraph("Mental Health AI", title_style))
elements.append(Paragraph("Dashboard & Diagnostic System", styles['Heading2']))
elements.append(Spacer(1, 0.3*inch))
elements.append(Paragraph(f"Documentation | Generated on {datetime.now().strftime('%B %d, %Y')}", styles['Normal']))
elements.append(Spacer(1, 0.5*inch))

# Table of Contents
elements.append(PageBreak())
elements.append(Paragraph("Table of Contents", heading1_style))
elements.append(Spacer(1, 0.2*inch))
toc_items = [
    "1. Project Overview",
    "2. Architecture & Workflow",
    "3. Technology Stack",
    "4. Project Structure",
    "5. Backend Code Explanation",
    "6. Frontend Features",
    "7. Installation & Setup",
    "8. Usage Guide",
    "9. API Endpoints",
    "10. Future Enhancements"
]
for item in toc_items:
    elements.append(Paragraph(item, body_style))
    elements.append(Spacer(1, 0.1*inch))

# ================= Section 1: Project Overview =================
elements.append(PageBreak())
elements.append(Paragraph("1. Project Overview", heading1_style))
elements.append(Spacer(1, 0.2*inch))

overview_text = """
The <b>Mental Health AI Dashboard</b> is a web-based diagnostic system designed to provide users with clinical lifestyle analysis and mental health recommendations. This system leverages machine learning to predict mental health conditions (Normal, Anxiety, Depression, Burnout) based on user-provided lifestyle metrics and demographic information.

<b>Key Objectives:</b>
<br/>• Provide quick, accessible mental health assessments
<br/>• Deliver personalized treatment recommendations
<br/>• Support clinical decision-making with ML predictions
<br/>• Offer a modern, intuitive user interface
<br/>• Ensure data privacy and secure form handling
"""
elements.append(Paragraph(overview_text, body_style))
elements.append(Spacer(1, 0.2*inch))

# ================= Section 2: Architecture & Workflow =================
elements.append(Paragraph("2. Architecture & Workflow", heading1_style))
elements.append(Spacer(1, 0.2*inch))

elements.append(Paragraph("System Flow Diagram:", heading2_style))
elements.append(Spacer(1, 0.1*inch))

flow_text = """
<b>User Landing Page</b> → <b>Input Form</b> → <b>Data Capture</b> → <b>ML Prediction</b> → <b>Clinical Decision Logic</b> → <b>Results Display</b>
"""
elements.append(Paragraph(flow_text, body_style))
elements.append(Spacer(1, 0.2*inch))

elements.append(Paragraph("Step-by-Step Workflow:", heading2_style))
elements.append(Spacer(1, 0.1*inch))

workflow_items = [
    ("<b>1. Landing Page:</b> User arrives at the landing page with smooth animations and a call-to-action button to start assessment.", body_style),
    ("<b>2. Form Submission:</b> User enters personal data (age, gender, occupation) and lifestyle metrics (sleep, stress, anxiety, etc.).", body_style),
    ("<b>3. Data Processing:</b> Python backend captures form data and converts it into a structured DataFrame.", body_style),
    ("<b>4. ML Prediction:</b> Pre-trained model (mental_health_model.pkl) predicts diagnosis based on input features.", body_style),
    ("<b>5. Clinical Decision Logic:</b> Decision-support system maps prediction to severity and treatment recommendations.", body_style),
    ("<b>6. Results Display:</b> Frontend displays diagnosis, severity, and personalized treatment plan.", body_style),
]
for item_text, item_style in workflow_items:
    elements.append(Paragraph(item_text, item_style))
    elements.append(Spacer(1, 0.08*inch))

# ================= Section 3: Technology Stack =================
elements.append(PageBreak())
elements.append(Paragraph("3. Technology Stack", heading1_style))
elements.append(Spacer(1, 0.2*inch))

tech_data = [
    ["Category", "Technology", "Purpose"],
    ["Backend Framework", "Flask (Python)", "HTTP routing, request handling, session management"],
    ["Data Processing", "Pandas", "DataFrame manipulation, data transformation"],
    ["Machine Learning", "Scikit-learn (joblib)", "Pre-trained model loading and predictions"],
    ["Frontend", "HTML5 + CSS3", "Semantic markup, responsive layouts"],
    ["Styling", "Tailwind CSS", "Utility-first CSS, responsive design"],
    ["Animations", "CSS + JavaScript", "Smooth transitions, reveal effects"],
    ["Icons & Components", "Magic UI CDN", "Pre-built UI components"],
    ["Fonts", "Google Fonts (Manrope)", "Premium typography"],
    ["Version Control", "Git + GitHub", "Source code management"],
    ["Deployment", "Flask Development Server", "Local testing and development"],
]

tech_table = Table(tech_data, colWidths=[1.5*inch, 1.8*inch, 2.2*inch])
tech_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2563eb')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 11),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('FONTSIZE', (0, 1), (-1, -1), 9),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9fafb')]),
]))
elements.append(tech_table)
elements.append(Spacer(1, 0.2*inch))

# ================= Section 4: Project Structure =================
elements.append(Paragraph("4. Project Structure", heading1_style))
elements.append(Spacer(1, 0.2*inch))

structure_text = """
<b>mental_health_app/</b><br/>
├── app.py                           <i>(Main Flask application)</i><br/>
├── mental_health_model.pkl          <i>(Pre-trained ML model)</i><br/>
├── templates/                       <i>(HTML templates)</i><br/>
│   ├── landing.html                 <i>(Landing page with animations)</i><br/>
│   └── index.html                   <i>(Dashboard & form page)</i><br/>
├── .git/                            <i>(Git version control)</i><br/>
├── .venv/                           <i>(Python virtual environment)</i><br/>
└── requirements.txt                 <i>(Python dependencies)</i><br/>
"""
elements.append(Paragraph(structure_text, code_style))
elements.append(Spacer(1, 0.2*inch))

# ================= Section 5: Backend Code Explanation =================
elements.append(PageBreak())
elements.append(Paragraph("5. Backend Code Explanation", heading1_style))
elements.append(Spacer(1, 0.2*inch))

elements.append(Paragraph("5.1 App Initialization & Model Loading", heading2_style))
code_init = """
from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

app = Flask(__name__)
model = joblib.load('mental_health_model.pkl')
"""
elements.append(Paragraph(code_init, code_style))
elements.append(Paragraph("The Flask app is initialized and the pre-trained ML model is loaded from a pickle file during startup.", body_style))
elements.append(Spacer(1, 0.1*inch))

elements.append(Paragraph("5.2 Landing Page Route", heading2_style))
code_landing = """
@app.route('/', methods=['GET'])
def landing():
    """Landing page with smooth animations"""
    return render_template('landing.html')
"""
elements.append(Paragraph(code_landing, code_style))
elements.append(Paragraph("Simple GET route that serves the landing page template with premium animations and branding.", body_style))
elements.append(Spacer(1, 0.1*inch))

elements.append(Paragraph("5.3 Dashboard Route - Data Capture", heading2_style))
code_capture = """
if request.method == 'POST':
    try:
        captured_data = {
            'age': int(request.form.get('age', 25)),
            'sleep_hours': float(request.form.get('sleep_hours', 7.0)),
            'anxiety_score': int(request.form.get('anxiety_score', 5)),
            'depression_score': int(request.form.get('depression_score', 5)),
            'stress_level': int(request.form.get('stress_level', 5)),
            # ... additional fields
        }
"""
elements.append(Paragraph(code_capture, code_style))
elements.append(Paragraph("Form data is extracted from POST request with default fallback values.", body_style))
elements.append(Spacer(1, 0.1*inch))

elements.append(Paragraph("5.4 DataFrame Construction & Prediction", heading2_style))
code_df = """
# Build DataFrame matching model's expected features
user_df = pd.DataFrame(5.0, index=[0], columns=model.feature_names_in_)
for col, val in captured_data.items():
    if col in user_df.columns:
        user_df.at[0, col] = val

# Make prediction
ai_diagnosis = model.predict(user_df)[0]
"""
elements.append(Paragraph(code_df, code_style))
elements.append(Paragraph("A pandas DataFrame is constructed with all model features. Features not in the form are initialized with default value (5.0). The ML model then predicts the diagnosis.", body_style))
elements.append(Spacer(1, 0.1*inch))

elements.append(Paragraph("5.5 Clinical Decision Logic", heading2_style))
code_logic = """
logic_map = {
    "Normal": {"severity": "None", "cure": "Maintain current lifestyle..."},
    "Anxiety": {"severity": "Moderate", "cure": "Consider CBT, deep breathing..."},
    "Depression": {"severity": "High", "cure": "Consult psychiatrist..."},
    "Burnout": {"severity": "Medium", "cure": "Set work boundaries..."}
}

results = logic_map.get(ai_diagnosis, {...})
ai_severity = results['severity']
ai_cure = results['cure']
"""
elements.append(Paragraph(code_logic, code_style))
elements.append(Paragraph("Based on ML prediction, a decision-support dictionary maps diagnosis to clinical severity and treatment recommendations.", body_style))

# ================= Section 6: Frontend Features =================
elements.append(PageBreak())
elements.append(Paragraph("6. Frontend Features", heading1_style))
elements.append(Spacer(1, 0.2*inch))

elements.append(Paragraph("6.1 Landing Page Features", heading2_style))
landing_features = [
    "Aurora-inspired gradient background (purple, cyan, green blend)",
    "Premium animated hero text with smooth fade-in effects",
    "Centered CTA button with hover effects and smooth transitions",
    "Responsive design for mobile and desktop",
    "Custom CSS animations and parallax effects",
]
for feature in landing_features:
    elements.append(Paragraph(f"• {feature}", body_style))
elements.append(Spacer(1, 0.1*inch))

elements.append(Paragraph("6.2 Dashboard Features", heading2_style))
dashboard_features = [
    "Premium dark gradient background (black/blue/purple/white tones)",
    "Multi-section form with staggered reveal animations",
    "Three main sections: Basic Info, Lifestyle Metrics, Mental Health Matrices",
    "Real-time form validation and data capture",
    "Interactive result cards with animated appearance",
    "Social media links section for developer contact",
    "Responsive grid layout (1 column mobile, 3 columns desktop)",
]
for feature in dashboard_features:
    elements.append(Paragraph(f"• {feature}", body_style))
elements.append(Spacer(1, 0.1*inch))

elements.append(Paragraph("6.3 Form Elements", heading2_style))
form_elements = """
<b>Section 1 - Basic Information:</b> Age, Gender, Occupation<br/>
<b>Section 2 - Lifestyle Metrics:</b> Sleep hours, Sleep quality, Physical activity days<br/>
<b>Section 3 - Mental Health Matrices:</b> Stress level, Anxiety score, Depression score, Academic pressure, Concentration, Social support<br/>
"""
elements.append(Paragraph(form_elements, body_style))

# ================= Section 7: Installation & Setup =================
elements.append(PageBreak())
elements.append(Paragraph("7. Installation & Setup", heading1_style))
elements.append(Spacer(1, 0.2*inch))

setup_code = """
# 1. Clone the repository
git clone https://github.com/tamas2006/mental_health_app.git
cd mental_health_app

# 2. Create virtual environment
python -m venv .venv

# 3. Activate virtual environment
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

# 4. Install dependencies
pip install flask pandas scikit-learn joblib

# 5. Run the Flask app
python app.py

# 6. Access the app
# Open browser and navigate to: http://localhost:5000
"""
elements.append(Paragraph(setup_code, code_style))

# ================= Section 8: Usage Guide =================
elements.append(PageBreak())
elements.append(Paragraph("8. Usage Guide", heading1_style))
elements.append(Spacer(1, 0.2*inch))

usage_steps = [
    ("<b>Step 1:</b> Start the Flask application (python app.py)", body_style),
    ("<b>Step 2:</b> Open browser and go to http://localhost:5000", body_style),
    ("<b>Step 3:</b> Click the CTA button on the landing page", body_style),
    ("<b>Step 4:</b> Fill out the assessment form with your lifestyle data", body_style),
    ("<b>Step 5:</b> Click 'RUN CLINICAL ANALYSIS' button", body_style),
    ("<b>Step 6:</b> View your diagnosis, severity level, and personalized treatment plan", body_style),
    ("<b>Step 7:</b> Connect via social media links to contact the developer", body_style),
]
for step_text, step_style in usage_steps:
    elements.append(Paragraph(step_text, step_style))
    elements.append(Spacer(1, 0.08*inch))

# ================= Section 9: API Endpoints =================
elements.append(PageBreak())
elements.append(Paragraph("9. API Endpoints", heading1_style))
elements.append(Spacer(1, 0.2*inch))

api_data = [
    ["Endpoint", "Method", "Description", "Response"],
    ["/", "GET", "Serve landing page", "HTML template (landing.html)"],
    ["/dashboard", "GET", "Serve dashboard form", "HTML template (index.html)"],
    ["/dashboard", "POST", "Process form & return predictions", "HTML with diagnosis, severity, cure"],
]

api_table = Table(api_data, colWidths=[1.2*inch, 0.8*inch, 1.8*inch, 1.2*inch])
api_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2563eb')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('FONTSIZE', (0, 1), (-1, -1), 8),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9fafb')]),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
]))
elements.append(api_table)

# ================= Section 10: Future Enhancements =================
elements.append(PageBreak())
elements.append(Paragraph("10. Future Enhancements", heading1_class=heading1_style))
elements.append(Spacer(1, 0.2*inch))

enhancements = [
    "User authentication and data persistence (database integration)",
    "Historical data tracking and progress visualization",
    "Advanced analytics dashboard for administrators",
    "Mobile app version (React Native / Flutter)",
    "Integration with real healthcare providers",
    "Multi-language support",
    "Export reports as PDF",
    "Real-time notifications for critical mental health alerts",
    "Integration with wearable devices (heart rate, sleep tracking)",
    "API documentation with Swagger/OpenAPI",
]
for enhancement in enhancements:
    elements.append(Paragraph(f"• {enhancement}", body_style))

elements.append(Spacer(1, 0.3*inch))

footer_text = """
<b>Project Repository:</b> https://github.com/tamas2006/mental_health_app<br/>
<b>Developer Contact:</b> Connect via social links on the dashboard<br/>
<b>Last Updated:</b> June 27, 2026<br/>
"""
elements.append(Paragraph(footer_text, body_style))

# Build PDF
doc.build(elements)
print("✅ PDF Documentation generated successfully: Mental_Health_AI_Documentation.pdf")
