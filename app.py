from flask import Flask, render_template, request
import fitz
import os

app = Flask(__name__)

# Skill sets for different careers
SKILLS = {
    "web": ["html", "css", "javascript", "react", "bootstrap", "tailwind",
            "responsive", "api", "git", "github", "dom"],
    
    "python": ["python", "django", "flask", "api", "pandas", "numpy",
               "matplotlib", "sql", "git", "object oriented programming"],
    
    "java": ["java", "spring", "spring boot", "hibernate", "jdbc",
             "oops", "rest api", "maven", "junit"],
    
    "datascience": ["python", "machine learning", "deep learning",
                    "pandas", "numpy", "matplotlib", "statistics",
                    "scikit-learn", "data preprocessing"]
}

def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text()
    return text.lower()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    role = request.form.get("role")
    file = request.files.get("resume")

    file_path = "uploaded_resume.pdf"
    file.save(file_path)

    extracted_text = extract_text_from_pdf(file_path)

    required_skills = SKILLS.get(role, [])
    found = []
    missing = []

    for skill in required_skills:
        if skill.lower() in extracted_text:
            found.append(skill)
        else:
            missing.append(skill)

    score = round((len(found) / len(required_skills)) * 100)

    return render_template(
        "result.html",
        score=score,
        found=found,
        missing=missing,
        role=role
    )

if __name__ == "__main__":
    app.run(debug=True)