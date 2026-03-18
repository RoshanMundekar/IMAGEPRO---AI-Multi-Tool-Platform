from google import genai
from PIL import Image
from io import BytesIO
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

prompt = "A cinematic photo of an ancient temple in Hampi at sunset, ultra realistic"

response = client.models.generate_images(
    model="models/gemini-2.5-flash",
    prompt=prompt,
    config={
        "image_size": "1024x1024"
    }
)

image_bytes = response.generated_images[0].image.image_bytes

image = Image.open(BytesIO(image_bytes))
image.save("generated_image.png")
image.show()