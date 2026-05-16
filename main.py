import json
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Configure the Gemini API client using your API key
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

with open("data/final_profile.json") as f:
    profile = json.load(f)

with open("prompts/cv_prompt.txt") as f:
    prompt = f.read()

full_prompt = prompt + "\n\n" + json.dumps(profile)

# Generate the response using the modernized google.genai package
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=full_prompt,
)

latex = response.text

# Ensure the output directory exists
os.makedirs("output", exist_ok=True)

with open("output/cv.tex", "w") as f:
    f.write(latex)

print("Generated LaTeX CV")
