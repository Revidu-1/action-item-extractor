from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Your saved prompt configuration
PROMPT_ID = "pmpt_6916fa5c568081948aa723b1047f5c6104b256c423d6c7b5"
PROMPT_VERSION = "2"
MODEL = "gpt-4o"


def extract_actions(transcript: str):
    """
    Use the agent to extract action items from a meeting transcript.
    
    Args:
        transcript: The meeting transcript text or any user input
        
    Returns:
        Response object from the agent
    """
    # OpenAI requires the word "json" in the input when using JSON format
    # Prepend instruction to ensure JSON response
    input_text = f"Please extract action items and return as JSON:\n\n{transcript}"
    
    response = client.responses.create(
        model=MODEL,
        prompt={
            "id": PROMPT_ID,
            "version": PROMPT_VERSION
        },
        input=input_text
    )
    return response
