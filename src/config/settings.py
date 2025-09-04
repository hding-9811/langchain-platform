# settings.py

# This file contains configuration settings for the application, such as API keys, database configurations, and other environment-specific settings.

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_KEY = os.getenv('API_KEY')
    DATABASE_URL = os.getenv('DATABASE_URL')
    DEBUG = os.getenv('DEBUG', 'False').lower() in ['true', '1', 't']
    SECRET_KEY = os.getenv('SECRET_KEY', 'your_default_secret_key')
    MODEL_NAME = os.getenv('MODEL_NAME', 'gpt-3.5-turbo')  # Default model name
    BASE_URL = os.getenv('DATABASE_URL', 'https://api.openai.com/v1')  # Default base URL