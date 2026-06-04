from openai import OpenAI
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Read values from .env
API_KEY = os.getenv("OPENAI_API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")

# Create client
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

def get_ai_advice(prompt):
    """
    Generate AI-based supply chain recommendations.
    """

    try:

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are an expert Supply Chain Consultant.

                    Provide practical recommendations for:
                    - Inventory Optimization
                    - Supplier Management
                    - Logistics Improvement
                    - Risk Reduction
                    - Demand Forecasting
                    - Cost Optimization

                    Keep answers concise, professional,
                    and suitable for business presentations.
                    """
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"


# Test locally
if __name__ == "__main__":

    print("MODEL =", MODEL_NAME)

    answer = get_ai_advice(
        "How can I reduce supply chain delays?"
    )

    print("\nAI RESPONSE:\n")
    print(answer)