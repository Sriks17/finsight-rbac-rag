import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API keys from environment variables
openapi_key = os.getenv("OPENAI_API_KEY", "")
langchain_key = os.getenv("LANGCHAIN_API_KEY", "")
cohere_api_key = os.getenv("COHERE_API_KEY", "")

# Validate that required keys are set
if not openapi_key:
    print("WARNING: OPENAI_API_KEY is not set in environment variables")
if not langchain_key:
    print("WARNING: LANGCHAIN_API_KEY is not set in environment variables")
if not cohere_api_key:
    print("WARNING: COHERE_API_KEY is not set in environment variables")
