from dotenv import load_dotenv
import requests

import os

load_dotenv()

API_TOKEN = os.getenv("HF_TOKEN")

API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"

headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}


import requests

def generate_background(prompt, output_path):

    url = f"https://image.pollinations.ai/prompt/{prompt}"

    img = requests.get(url).content

    with open(output_path, "wb") as f:
        f.write(img)

    print("Generated!")