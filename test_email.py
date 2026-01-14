# test_email.py
import smtplib
from email.mime.text import MIMEText

def test_email():
    try:
        SMTP_SERVER = "smtp.gmail.com"
        SMTP_PORT = 587
        EMAIL_ADDRESS = "pvsk435@gmail.com"
        EMAIL_PASSWORD = "vrjqkmcejzhmyxrn"
        
        msg = MIMEText('Test email from your application')
        msg['Subject'] = 'Test Email'
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = "pvsk435@gmail.com"  # Send to yourself for testing
        
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
        
        print("Email sent successfully!")
        return True
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
        return False

if __name__ == "__main__":
    test_email()