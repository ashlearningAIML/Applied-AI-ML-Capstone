from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# -----------------------------
# Load Environment Variables
# -----------------------------
dotenv_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path)

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise Exception("OPENROUTER_API_KEY not found! Check your .env file.")

print("✅ API Key loaded successfully!")

# -----------------------------
# Create OpenRouter Client
# -----------------------------
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# -----------------------------
# Input Validation
# -----------------------------
def validate_inputs(income, age, rooms):

    if income < 0:
        return False, "Median Income cannot be negative."

    if age < 0:
        return False, "House Age cannot be negative."

    if rooms <= 0:
        return False, "Average Rooms must be greater than zero."

    return True, ""


# -----------------------------
# User Input
# -----------------------------
try:
    income = float(input("Enter Median Income: "))
    age = float(input("Enter House Age: "))
    rooms = float(input("Enter Average Rooms: "))

except ValueError:
    print("❌ Please enter valid numeric values.")
    exit()

valid, message = validate_inputs(income, age, rooms)

if not valid:
    print("❌ Validation Error:", message)
    exit()

# -----------------------------
# Prompt
# -----------------------------
prompt = f"""
You are an AI Housing Advisor.

Analyse this housing record.

Median Income = {income}
House Age = {age}
Average Rooms = {rooms}

Provide:

1. Summary
2. Price Category
3. Investment Recommendation

Keep the answer concise.
"""

# -----------------------------
# Call LLM
# -----------------------------
try:

    response = client.chat.completions.create(

        model="tencent/hy3:free",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        max_tokens=300
    )

    message = response.choices[0].message

    print("\n==============================")
    print("Housing Analysis")
    print("==============================\n")

    # Standard models
    if message.content:
        print(message.content)

    # Hy3 reasoning models
    elif hasattr(message, "reasoning") and message.reasoning:
        print(message.reasoning)

    # Fallback
    else:
        print(message)

except Exception as e:

    print("\n❌ API Error")
    print(e)