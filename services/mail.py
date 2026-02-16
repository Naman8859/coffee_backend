from flask_mail import Mail, Message

mail = Mail()

def send_verification_email(app, email, verify_link):
    msg = Message(
        subject="Verify Your Email",
        recipients=[email],
        body=f"Click this link to verify your email:\n{verify_link}"
    )
    mail.send(msg)
