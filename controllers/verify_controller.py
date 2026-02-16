from flask import request
from flask_jwt_extended import decode_token
from models.user_model import verify_user

def verify_email():
    token = request.args.get("token")
    decoded = decode_token(token)
    verify_user(decoded["sub"])

    return """
    <html>
    <body style="text-align:center;margin-top:50px">
    <h2>Email verified successfully</h2>
    <p>Go back to your app and login</p>
    <a href="myapp://email-verified">
    <button style="padding:15px;font-size:16px">Open App</button>
    </a>
    </body>
    </html>
    """
