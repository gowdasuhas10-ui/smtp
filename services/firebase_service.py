import requests
import json
from config import Config

class FirebaseService:
    @staticmethod
    def get_database_url():
        """Get Firebase Realtime Database URL"""
        return f"{Config.FIREBASE_URL}/users.json"

    @staticmethod
    def create_user(user_data):
        """Create a new user in Firebase"""
        try:
            url = FirebaseService.get_database_url()
            response = requests.post(url, json=user_data)

            if response.status_code == 200:
                return True, response.json().get('name')  # Firebase returns unique ID
            else:
                return False, "Failed to create user"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def get_user_by_email(email):
        """Get user by email from Firebase"""
        try:
            url = FirebaseService.get_database_url()
            response = requests.get(url)

            if response.status_code == 200:
                users = response.json()
                if users:
                    for user_id, user_data in users.items():
                        if user_data.get('email') == email:
                            user_data['id'] = user_id
                            return True, user_data
                return False, None
            else:
                return False, None
        except Exception as e:
            return False, None

    @staticmethod
    def update_user(user_id, user_data):
        """Update user data in Firebase"""
        try:
            url = f"{Config.FIREBASE_URL}/users/{user_id}.json"
            response = requests.patch(url, json=user_data)

            if response.status_code == 200:
                return True, "User updated successfully"
            else:
                return False, "Failed to update user"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def delete_user(user_id):
        """Delete user from Firebase"""
        try:
            url = f"{Config.FIREBASE_URL}/users/{user_id}.json"
            response = requests.delete(url)

            if response.status_code == 200:
                return True, "User deleted successfully"
            else:
                return False, "Failed to delete user"
        except Exception as e:
            return False, str(e)
