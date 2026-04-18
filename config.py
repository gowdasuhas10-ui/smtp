import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-this')

    # Firebase
    FIREBASE_URL = os.getenv('FIREBASE_URL')  # https://your-project.firebaseio.com
    FIREBASE_API_KEY = os.getenv('FIREBASE_API_KEY')

    # Gmail SMTP
    GMAIL_USER = os.getenv('GMAIL_USER')  # your-email@gmail.com
    GMAIL_APP_PASSWORD = os.getenv('GMAIL_APP_PASSWORD')  # 16-character app password

    # OTP Settings
    OTP_EXPIRY_MINUTES = 5
    OTP_LENGTH = 6
