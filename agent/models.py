
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY environment variable is not set. "
        "Please set it in your .env file or environment."
    )

# Note: gemini-3.1-flash-lite uses fixed sampling defaults and ignores temperature.
model = init_chat_model(
    model="gemini-3.1-flash-lite",
    model_provider="google_genai",
    api_key=API_KEY,
    max_retries=1,
)

