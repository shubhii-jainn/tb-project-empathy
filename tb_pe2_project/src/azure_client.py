import os
from openai import AzureOpenAI

def get_openai_client():
    client = AzureOpenAI(
        api_key        = os.getenv("OPENAI_API_KEY"),
        azure_endpoint = os.getenv("OPENAI_API_ENDPOINT"),
        api_version    = "2025-01-01-preview"
    )
    # Ensure environment variables OPENAI_API_KEY, OPENAI_API_BASE etc. are set beforehand
    return client
