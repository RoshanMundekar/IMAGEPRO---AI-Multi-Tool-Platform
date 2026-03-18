import google.generativeai as genai
from PIL import Image
import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv(override=True)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env")

# Configure Gemini
genai.configure(api_key=api_key)

model = genai.GenerativeModel(
    "models/gemini-2.5-flash",
    generation_config={"temperature": 0.8}
)

prompt = """
Describe this picture, landscape, buildings, country, settings and art style.
Identify any signs and indicate what they may suggest.
"""
def generate_image_caption_ai(image_path):
    try:

        img = Image.open(image_path)

        response = model.generate_content(
            [prompt, img]
        )

        return response.text

    except Exception as e:
        return f"Error generating caption: {str(e)}"


# Test image
# image_path = r"C:\Users\Admin\Downloads\20260227_160943.jpg"

# caption = generate_image_caption_ai(image_path)

# print("Caption:", caption)