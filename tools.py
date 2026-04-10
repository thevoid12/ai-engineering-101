import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


def add(a: int, b: int) -> int:
    """Add two numbers together."""
    print("this tool is called!")
    return a + b


response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="What is 3 + 5?",
    config={"tools": [add]},
)

print(response.text)
