import random
import string
from datetime import datetime, timedelta
from config import Config

# In-memory OTP storage (use Redis in production)
otp_storage = {}

class OTPService:
    @staticmethod
    def generate_otp():
        """Generate a 6-digit OTP"""
        return ''.join(random.choices(string.digits, k=Config.OTP_LENGTH))

    @staticmethod
    def store_otp(email, otp):
        """Store OTP with expiry time"""
        expiry = datetime.now() + timedelta(minutes=Config.OTP_EXPIRY_MINUTES)
        otp_storage[email] = {
            'otp': otp,
            'expiry': expiry
        }

    @staticmethod
    def verify_otp(email, otp):
        """Verify OTP and check expiry"""
        if email not in otp_storage:
            return False, "OTP not found. Please request a new one."

        stored_data = otp_storage[email]

        # Check if OTP expired
        if datetime.now() > stored_data['expiry']:
            del otp_storage[email]
            return False, "OTP has expired. Please request a new one."

        # Verify OTP
        if stored_data['otp'] == otp:
            del otp_storage[email]  # Remove OTP after successful verification
            return True, "OTP verified successfully"

        return False, "Invalid OTP. Please try again."

    @staticmethod
    def clear_otp(email):
        """Clear OTP from storage"""
        if email in otp_storage:
            del otp_storage[email]
