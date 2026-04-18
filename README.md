# OTP-Based Authentication System

A secure authentication system with email OTP verification built with Flask, Firebase Realtime Database, and Gmail SMTP.

## Features

- ✅ User Registration with Email Verification
- ✅ Two-Factor Authentication (2FA) with OTP
- ✅ Secure Password Hashing (bcrypt)
- ✅ Session Management
- ✅ OTP Expiration (5 minutes)
- ✅ Resend OTP Functionality
- ✅ Responsive UI Design
- ✅ Firebase Realtime Database Integration
- ✅ Gmail SMTP Email Service

## Tech Stack

- **Backend**: Python (Flask)
- **Frontend**: HTML, CSS, Vanilla JavaScript
- **Database**: Firebase Realtime Database
- **Email**: Gmail SMTP with App Password
- **Security**: bcrypt password hashing

## Project Structure

```
project-root/
│
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create this)
├── .env.example               # Example environment file
│
├── routes/
│   ├── auth.py                # Authentication routes
│   └── dashboard.py           # Dashboard routes
│
├── services/
│   ├── otp_service.py         # OTP generation & validation
│   ├── email_service.py       # Email sending service
│   └── firebase_service.py    # Firebase database operations
│
├── templates/
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   ├── verify_otp.html        # OTP verification page
│   └── dashboard.html         # User dashboard
│
└── static/
    ├── css/
    │   └── styles.css         # Application styles
    └── js/
        ├── login.js           # Login page logic
        ├── register.js        # Registration page logic
        ├── verify_otp.js      # OTP verification logic
        └── dashboard.js       # Dashboard logic
```

## Setup Instructions

### 1. Firebase Setup

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project (or use existing one)
3. Navigate to **Realtime Database** in the left sidebar
4. Click **Create Database**
5. Choose **Start in test mode** (for development)
6. Click **Enable**
7. Copy your database URL (format: `https://your-project-id.firebaseio.com`)
8. Go to **Project Settings** > **Service accounts** > **Database secrets**
9. Note your database URL for the `.env` file

### 2. Gmail SMTP Setup

1. Go to your [Google Account](https://myaccount.google.com/)
2. Navigate to **Security**
3. Enable **2-Step Verification** (if not already enabled)
4. Go to **App passwords** (search for it in the account search bar)
5. Select app: **Mail**
6. Select device: **Other (Custom name)** → Enter "Flask OTP App"
7. Click **Generate**
8. Copy the 16-character app password (no spaces)
9. Save this password for the `.env` file

### 3. Python Environment Setup

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```env
# Flask Configuration
SECRET_KEY=your-secret-key-here-generate-random-string

# Firebase Configuration
FIREBASE_URL=https://your-project-id.firebaseio.com
FIREBASE_API_KEY=your-firebase-api-key

# Gmail SMTP Configuration
GMAIL_USER=your-email@gmail.com
GMAIL_APP_PASSWORD=your-16-char-app-password

# Application Settings
FLASK_ENV=development
```

**Generate a secure SECRET_KEY:**

```python
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage Flow

### Registration Flow

1. Navigate to `http://localhost:5000/register`
2. Enter name, email, and password
3. Click **Register**
4. Check your email for the 6-digit OTP
5. Enter OTP on the verification page
6. Upon successful verification, you'll be redirected to the dashboard

### Login Flow

1. Navigate to `http://localhost:5000/`
2. Enter email and password
3. Click **Login**
4. Check your email for the 6-digit OTP (2FA)
5. Enter OTP on the verification page
6. Upon successful verification, you'll be redirected to the dashboard

## API Endpoints

### Authentication Routes (`/auth`)

- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `POST /auth/verify-otp` - Verify OTP code
- `POST /auth/resend-otp` - Resend OTP
- `POST /auth/logout` - Logout user

### Dashboard Routes (`/dashboard`)

- `GET /dashboard/` - Dashboard page
- `GET /dashboard/user-info` - Get current user information

## Security Features

1. **Password Hashing**: Uses bcrypt with salt
2. **Session Management**: Flask sessions with expiry
3. **OTP Expiration**: OTPs expire after 5 minutes
4. **Input Validation**: Frontend and backend validation
5. **HTTPS Recommended**: Use HTTPS in production
6. **Environment Variables**: Sensitive data in `.env` file

## Database Structure (Firebase)

```json
{
  "users": {
    "user_id_1": {
      "name": "John Doe",
      "email": "john@example.com",
      "password": "hashed_password_here"
    },
    "user_id_2": {
      "name": "Jane Smith",
      "email": "jane@example.com",
      "password": "hashed_password_here"
    }
  }
}
```

## Email Template

The OTP email includes:
- Professional HTML formatting
- Large, centered OTP code
- Expiration time notice
- Security warning

## Troubleshooting

### Gmail SMTP Issues

- **Error: Username and Password not accepted**
  - Make sure you're using an App Password, not your regular Gmail password
  - Verify 2-Step Verification is enabled
  - Check if the App Password is correct (16 characters, no spaces)

### Firebase Issues

- **Error: Permission denied**
  - Check Firebase Realtime Database rules
  - For development, use test mode rules
  - For production, implement proper security rules

### OTP Not Received

- Check spam/junk folder
- Verify GMAIL_USER and GMAIL_APP_PASSWORD in `.env`
- Check console for error messages
- Ensure internet connection is stable

## Production Deployment Checklist

- [ ] Change `SECRET_KEY` to a strong random string
- [ ] Set Firebase security rules
- [ ] Use HTTPS (SSL certificate)
- [ ] Use Redis for OTP storage instead of in-memory
- [ ] Enable CORS only for your domain
- [ ] Set `FLASK_ENV=production`
- [ ] Use a production-grade WSGI server (gunicorn)
- [ ] Implement rate limiting
- [ ] Add logging and monitoring
- [ ] Regular security audits

## License

MIT License

## Support

For issues and questions, please open an issue on GitHub.
