import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import Config

class EmailService:
    @staticmethod
    def send_otp_email(to_email, otp, name="User"):
        """Send OTP via Gmail SMTP"""
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = 'Your OTP Code - Secure Authentication'
            msg['From'] = Config.GMAIL_USER
            msg['To'] = to_email

            # Email body
            text = f"""
            Hello {name},

            Your OTP code is: {otp}

            This code will expire in {Config.OTP_EXPIRY_MINUTES} minutes.

            If you didn't request this code, please ignore this email.

            Best regards,
            Security Team
            """

            html = f"""
            <html>
                <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                    <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
                        <h2 style="color: #4CAF50;">OTP Verification</h2>
                        <p>Hello <strong>{name}</strong>,</p>
                        <p>Your OTP code is:</p>
                        <div style="background-color: #f4f4f4; padding: 15px; text-align: center; font-size: 32px; font-weight: bold; letter-spacing: 5px; color: #4CAF50; border-radius: 5px; margin: 20px 0;">
                            {otp}
                        </div>
                        <p style="color: #666;">This code will expire in <strong>{Config.OTP_EXPIRY_MINUTES} minutes</strong>.</p>
                        <p style="color: #999; font-size: 12px; margin-top: 30px;">If you didn't request this code, please ignore this email.</p>
                        <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                        <p style="color: #999; font-size: 12px;">Best regards,<br>Security Team</p>
                    </div>
                </body>
            </html>
            """

            # Attach parts
            part1 = MIMEText(text, 'plain')
            part2 = MIMEText(html, 'html')
            msg.attach(part1)
            msg.attach(part2)

            # Send email
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(Config.GMAIL_USER, Config.GMAIL_APP_PASSWORD)
                server.send_message(msg)

            return True, "OTP sent successfully"

        except Exception as e:
            print(f"Error sending email: {str(e)}")
            return False, f"Failed to send OTP: {str(e)}"
