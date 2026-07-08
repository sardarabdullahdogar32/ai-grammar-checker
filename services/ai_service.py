import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key = os.getenv("GEMINI_API_KEY")
)

def correct_grammar(text: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"""
    You are an English grammar expert.
    Correct only the grammar of the following text.
    Do not change the meaning.
    Return only the corrected sentence.
    Text:
    {text}
    """
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
