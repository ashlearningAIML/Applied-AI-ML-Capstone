from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# Load environment variables
load_dotenv(Path(__file__).parent / ".env")

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise Exception("OPENROUTER_API_KEY not found!")

print("✅ API Key loaded successfully!")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

response = client.chat.completions.create(

    model="tencent/hy3:free",

    messages=[
        {
            "role": "user",
            "content": "Explain Machine Learning in exactly three sentences."
        }
    ],

    max_tokens=300
)

message = response.choices[0].message

print("\n=========== MODEL OUTPUT ===========\n")

# Normal models
if message.content:
    print(message.content)

# Hy3 reasoning models
elif hasattr(message, "reasoning") and message.reasoning:
    print(message.reasoning)

# Last fallback
else:
    print(message)