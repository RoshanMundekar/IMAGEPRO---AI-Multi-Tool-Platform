import torch
from diffusers import StableDiffusionPipeline

# Check device
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load model
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
)

pipe = pipe.to(device)

# Prompt
prompt = "a futuristic city at night, neon lights, cyberpunk style"

# Generate image
image = pipe(prompt).images[0]

# Save image
image.save("generated_image.png")

print("Image generated and saved!")