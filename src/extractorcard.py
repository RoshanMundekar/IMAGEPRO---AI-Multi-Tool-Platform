# import easyocr
# from PIL import Image
# import numpy as np
# import os
# from dotenv import load_dotenv  # Import dotenv to load environment variables
# import json
# import openai
# # Load environment variables from a .env file
# load_dotenv(override=True)
# # Setup OpenAI API Key
# openai.api_key = os.getenv("OPENAI_API_KEY")  # Ensure your OpenAI API key is set in the .env file

# # Load OCR model once at startup
# def load_ocr_model():
#     reader = easyocr.Reader(['en'])
#     return reader

# reader = load_ocr_model()

# # Function to extract text from an image using OCR
# def extract_text_from_image(image):
#     image_array = np.array(image)  # Convert PIL image to a NumPy array
#     result = reader.readtext(image_array)
#     result_text = " ".join([text[1] for text in result])  # Combine OCR text for prompt input
#     return result_text

# # Define the prompt template for OpenAI to generate JSON output
# def generate_prompt(text):
#     return f"""
#     Given the following text extracted from an image of a visiting card:

#     \"\"\"{text}\"\"\" 

#     Please extract the following details and format them in JSON. Ensure the output is a valid JSON string (i.e., without any additional explanation or extra text). If a cardholder name has only one word, place it in "first_name" and leave "last_name" empty. Additionally, if "country" is missing, infer it based on the "state" or "city" (e.g., assume "USA" for states like California or New York). 

#     Here are the details to extract:
#     - First name
#     - Last name
#     - Designation (e.g., job title like 'Manager', 'Engineer')
#     - Company name
#     - Phone number(s)
#     - Email address
#     - Website URL
#     - Street number and name
#     - City
#     - State
#     - Pincode
#     - Country

#     Return only the JSON, nothing else. The format should look like this (without the surrounding text or explanation):

#     {{
#         "first_name": "John",
#         "last_name": "Doe",
#         "designation": "Engineer",
#         "company_name": "XYZ Corp",
#         "phone_numbers": "+1234567890",
#         "email_address": "john.doe@example.com",
#         "website_url": "www.xyz.com",
#         "street_address": "123 Main St",
#         "city": "CityName",
#         "state": "StateName",
#         "pincode": "123456",
#         "country": "CountryName"
#     }}
#     """

# # Function to call the OpenAI API using ChatCompletion with GPT-3.5
# def extract_information_with_openai(image_text):
#     response = openai.ChatCompletion.create(
#         model="gpt-3.5-turbo",
#         messages=[
#             {"role": "system", "content": "You are a helpful assistant that extracts structured information from text."},
#             {"role": "user", "content": generate_prompt(image_text)}
#         ],
#         temperature=0.0  # Set temperature to 0 for deterministic output
#     )
    
#     # The model response is now a raw JSON string, so we directly parse it
#     try:
#         structured_data = json.loads(response.choices[0].message['content'])
#         return structured_data
#     except json.JSONDecodeError:
#         return {"error": "Failed to decode JSON from the response"}

# # Main function to process the visiting card image
# def extract_data_from_image(image_path):
#     # image = Image.open(image_path)  # Load the image
#     image_text = extract_text_from_image(image_path)  # Pass the image object, not the path
#     structured_data = extract_information_with_openai(image_text)  # Get structured data in JSON
#     # print(structured_data)
#     print(structured_data['first_name'])
#     return structured_data

from PIL import Image

# Pillow 10+ removed Image.ANTIALIAS — patch it back for easyocr compatibility
if not hasattr(Image, 'ANTIALIAS'):
    Image.ANTIALIAS = Image.LANCZOS

import easyocr
import numpy as np
import os
from dotenv import load_dotenv
import json
from groq import Groq

# Load environment variables
load_dotenv(override=True)

# Setup Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load OCR model once at startup
def load_ocr_model():
    reader = easyocr.Reader(['en'])
    return reader

reader = load_ocr_model()


# Extract text using OCR
def extract_text_from_image(image):
    image_array = np.array(image)  # Convert PIL image to a NumPy array
    result = reader.readtext(image_array)
    result_text = " ".join([text[1] for text in result])  # Combine OCR text for prompt input
    return result_text


# Prompt template
def generate_prompt(text):
    return f"""
Given the following text extracted from an image of a visiting card:

\"\"\"{text}\"\"\"

Please extract the following details and format them in JSON.

Return only JSON.

{{
    "first_name": "",
    "last_name": "",
    "designation": "",
    "company_name": "",
    "phone_numbers": "",
    "email_address": "",
    "website_url": "",
    "street_address": "",
    "city": "",
    "state": "",
    "pincode": "",
    "country": ""
}}
"""


# Call Groq API
def extract_information_with_groq(image_text):

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "You extract structured information from visiting cards."
            },
            {
                "role": "user",
                "content": generate_prompt(image_text)
            }
        ]
    )

    try:
        response_text = completion.choices[0].message.content
        structured_data = json.loads(response_text)
        return structured_data
    except json.JSONDecodeError:
        return {"error": "Failed to decode JSON from response", "raw": response_text}


# Main function
def extract_data_from_image(image_path):
    # image = Image.open(image_path)  # Load the image
    image_text = extract_text_from_image(image_path)  # Pass the image object, not the path
    structured_data = extract_information_with_groq(image_text)  # Get structured data in JSON
    # print(structured_data)
    print(structured_data['first_name'])
    return structured_data