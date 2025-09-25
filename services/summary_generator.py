from groq import Groq
import os

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_summary(text: str, max_tokens: int = 50) -> str:
    """
    Generate a brief summary of the given text using Groq's API.

    Args:
        text (str): The text to summarize.
        max_tokens (int): The maximum number of tokens for the summary.

    Returns:
        str: The generated summary.
    """
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",  # Replace with your desired model
        messages=[{"role": "user", "content": f"Summarize this resume in one short paragraph:\n{text}"}],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content.strip()
