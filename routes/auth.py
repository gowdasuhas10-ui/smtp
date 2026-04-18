from flask import Blueprint, request, jsonify, session
import bcrypt
from services.firebase_service import FirebaseService
from services.otp_service import OTPService
from services.email_service import EmailService

auth_bp = Blueprint('auth', __name__)

# Temporary storage for pending registrations
pending_registrations = {}

@auth_bp.route('/register', methods=['POST'])
def register():
    """Handle user registration"""
    try:
        data = request.json
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')

        # Validate input
        if not all([name, email, password]):
            return jsonify({'success': False, 'message': 'All fields are required'}), 400

        # Check if user already exists
        exists, user_data = FirebaseService.get_user_by_email(email)
        if exists and user_data:
            return jsonify({'success': False, 'message': 'Email already registered'}), 400

        # Hash password
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        # Generate OTP
        otp = OTPService.generate_otp()
        OTPService.store_otp(email, otp)

        # Store registration data temporarily
        pending_registrations[email] = {
            'name': name,
            'email': email,
            'password': hashed_password
        }

        # Send OTP email
        email_sent, message = EmailService.send_otp_email(email, otp, name)

        if email_sent:
            # Store email in session for OTP verification
            session['pending_email'] = email
            session['verification_type'] = 'register'
            return jsonify({'success': True, 'message': 'OTP sent to your email'}), 200
        else:
            return jsonify({'success': False, 'message': message}), 500

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """Handle user login"""
    try:
        data = request.json
        email = data.get('email')
        password = data.get('password')

        # Validate input
        if not all([email, password]):
            return jsonify({'success': False, 'message': 'All fields are required'}), 400

        # Get user from Firebase
        exists, user_data = FirebaseService.get_user_by_email(email)

        if not exists or not user_data:
            return jsonify({'success': False, 'message': 'Invalid email or password'}), 401

        # Verify password
        stored_password = user_data.get('password')
        if not bcrypt.checkpw(password.encode('utf-8'), stored_password.encode('utf-8')):
            return jsonify({'success': False, 'message': 'Invalid email or password'}), 401

        # Generate OTP for 2FA
        otp = OTPService.generate_otp()
        OTPService.store_otp(email, otp)

        # Send OTP email
        email_sent, message = EmailService.send_otp_email(email, otp, user_data.get('name'))

        if email_sent:
            # Store email in session for OTP verification
            session['pending_email'] = email
            session['verification_type'] = 'login'
            session['user_data'] = {
                'id': user_data.get('id'),
                'name': user_data.get('name'),
                'email': user_data.get('email')
            }
            return jsonify({'success': True, 'message': 'OTP sent to your email'}), 200
        else:
            return jsonify({'success': False, 'message': message}), 500

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@auth_bp.route('/verify-otp', methods=['POST'])
def verify_otp():
    """Verify OTP and complete registration or login"""
    try:
        data = request.json
        otp = data.get('otp')

        if not otp:
            return jsonify({'success': False, 'message': 'OTP is required'}), 400

        # Get email from session
        email = session.get('pending_email')
        verification_type = session.get('verification_type')

        if not email:
            return jsonify({'success': False, 'message': 'Session expired. Please try again'}), 400

        # Verify OTP
        is_valid, message = OTPService.verify_otp(email, otp)

        if not is_valid:
            return jsonify({'success': False, 'message': message}), 400

        # Handle registration
        if verification_type == 'register':
            if email in pending_registrations:
                user_data = pending_registrations[email]

                # Save to Firebase
                success, user_id = FirebaseService.create_user(user_data)

                if success:
                    # Clear pending registration
                    del pending_registrations[email]

                    # Set session
                    session['user'] = {
                        'id': user_id,
                        'name': user_data['name'],
                        'email': user_data['email']
                    }
                    session.permanent = True

                    return jsonify({'success': True, 'message': 'Registration successful'}), 200
                else:
                    return jsonify({'success': False, 'message': 'Failed to create user'}), 500
            else:
                return jsonify({'success': False, 'message': 'Registration data not found'}), 400

        # Handle login
        elif verification_type == 'login':
            user_data = session.get('user_data')
            if user_data:
                session['user'] = user_data
                session.permanent = True
                return jsonify({'success': True, 'message': 'Login successful'}), 200
            else:
                return jsonify({'success': False, 'message': 'User data not found'}), 400

        return jsonify({'success': False, 'message': 'Invalid verification type'}), 400

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@auth_bp.route('/resend-otp', methods=['POST'])
def resend_otp():
    """Resend OTP"""
    try:
        email = session.get('pending_email')

        if not email:
            return jsonify({'success': False, 'message': 'Session expired. Please try again'}), 400

        # Generate new OTP
        otp = OTPService.generate_otp()
        OTPService.store_otp(email, otp)

        # Get user name
        name = "User"
        if email in pending_registrations:
            name = pending_registrations[email].get('name', 'User')
        else:
            exists, user_data = FirebaseService.get_user_by_email(email)
            if exists and user_data:
                name = user_data.get('name', 'User')

        # Send OTP email
        email_sent, message = EmailService.send_otp_email(email, otp, name)

        if email_sent:
            return jsonify({'success': True, 'message': 'OTP resent successfully'}), 200
        else:
            return jsonify({'success': False, 'message': message}), 500

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Handle user logout"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'}), 200
