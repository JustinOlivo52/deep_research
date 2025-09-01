"""
Configuration module for Deep Research Streamlit App
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# Model Configuration
MODEL = "gpt-4.1"
MODEL_MINI = "gpt-4.1-mini"
TOOLS = [{"type": "web_search"}]

# Developer message definition
DEVELOPER_MESSAGE = """
You are an expert Deep Researcher.
You provide complete and in depth research to the user.
"""

# Streamlit Configuration
STREAMLIT_CONFIG = {
    "page_title": "Deep Research Assistant",
    "page_icon": "🔍",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}
