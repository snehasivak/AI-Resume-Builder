from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import re

app = Flask(__name__)

# Set up Google Gemini API
GOOGLE_API_KEY = "AIzaSyDQptrAGrC7zTIhqkthtqAPE-fiwMoJoEE"
genai.configure(api_key=GOOGLE_API_KEY)

# Use the correct model
MODEL_NAME = "gemini-1.5-pro-latest"

# Function to generate resume text using Gemini AI
def generate_resume_text(name, education, skills, experience, projects, linkedin, github, phone, email):
    prompt = f"""
    Create a professional resume for {name} with the following details:
    - Education: {education}
    - Skills: {skills}
    - Experience: {experience}
    - Projects: {projects}
    - LinkedIn: {linkedin}
    - GitHub: {github}
    - Phone: {phone}
    - Email: {email}

    Format the resume using clean, structured headings and bullet points.
    Ensure it follows the layout of top-rated resumes without unnecessary formatting symbols.
    """

    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(prompt)
        clean_resume = response.text.strip() if response.text else "No response from AI."

        # Remove any markdown-style bolding (* or **)
        clean_resume = re.sub(r"\*+", "", clean_resume)

        return clean_resume
    except Exception as e:
        return f"Error generating resume: {str(e)}"

# Home Route
@app.route("/")
def home():
    return render_template("index.html")

# API Endpoint to generate resume
# @app.route("/generate_resume", methods=["POST"])
# def generate_resume():
#     try:
#         data = request.get_json(force=True)
#         name = data.get("name")
#         education = data.get("education")
#         skills = data.get("skills")
#         experience = data.get("experience")
#         projects = data.get("projects")
#         linkedin = data.get("linkedin")
#         github = data.get("github")
#         phone = data.get("phone")
#         email = data.get("email")

#         if not all([name, education, skills, experience, projects, linkedin, github, phone, email]):
#             return jsonify({"error": "Missing required fields"}), 400

#         resume_text = generate_resume_text(name, education, skills, experience, projects, linkedin, github, phone, email)

#         return jsonify({
#             "resume": resume_text
#         })

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500

@app.route("/generate_resume", methods=["POST"])
def generate_resume():
    try:
        data = request.get_json(force=True)
        print("Received Data:", data)  # Debugging line
        
        resume_text = generate_resume_text(**data)
        print("Generated Resume:", resume_text)  # Debugging line
        
        return jsonify({"resume": resume_text})

    except Exception as e:
        print("Error:", str(e))  # Debugging line
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
