import google.generativeai as gen_ai
import os
from dotenv import load_dotenv

# Load environment variables (from your .env file)
load_dotenv()

# Configure the API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
gen_ai.configure(api_key=GOOGLE_API_KEY)

print("Listing available models for your API key...")
print("------------------------------------------")

# List all models
for model in gen_ai.list_models():
    # Check if the model supports the 'generateContent' method
    if 'generateContent' in model.supported_generation_methods:
        print(f"Model name: {model.name}")
        print(f"   Supported methods: {model.supported_generation_methods}\n")

print("------------------------------------------")
print("Find a model name above (like 'models/gemini-1.0-pro') and use it in your app.py")
