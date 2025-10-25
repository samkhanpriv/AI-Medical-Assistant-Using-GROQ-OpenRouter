# doctorBrain.py

# Step 1: Setup the OpenRouter API key
import os
from dotenv import load_dotenv
load_dotenv()  # must call it
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Step 2: Convert image to required format
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(image_file.read()).decode("utf-8")
    return encoded_image

# Step 3: Setup Multimodal LLM
from openai import OpenAI

def analyze_image_with_query(query, model, encode_image):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
    )
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": query},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{encode_image}"
                        },
                    },
                ],
            }
        ],
    )

    return response.choices[0].message.content
