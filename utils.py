import google.generativeai as genai

# Set your Gemini API key
genai.configure(api_key="AIzaSyDQptrAGrC7zTIhqkthtqAPE-fiwMoJoEE")  # Replace with your actual API key

# List all available models
for model in genai.list_models():
    print(model.name)