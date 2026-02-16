from flask import request, jsonify, current_app
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    get_jwt_identity
)
from werkzeug.security import generate_password_hash, check_password_hash
from models.user_model import *
from models.token_model import *
from services.mail import send_verification_email
from datetime import timedelta
import re


# -------------------------
# Utils
# -------------------------
def is_valid_email(email):
    if not email:
        return False
    email = email.strip()
    return re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email)


# -------------------------
# SIGNUP
# -------------------------
def signup():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    gender = request.form.get("gender", "").strip()

    # Basic validations
    if not name or not email or not password:
        return jsonify({
            "status": "error",
            "message": "All fields are required"
        }), 400

    if not is_valid_email(email):
        return jsonify({
            "status": "error",
            "message": "Invalid email address"
        }), 400

    if check_email_in_db(email):
        return jsonify({
            "status": "error",
            "message": "Email already exists"
        }), 409

    # Insert user
    insert_user(
        name,
        email,
        generate_password_hash(password),
        gender
    )

    # Create verification token
    verify_token = create_access_token(
        identity=email,
        expires_delta=timedelta(minutes=15)
    )
    BASE_URL = "https://192.168.92.145:8000"
    verify_link = f"{BASE_URL}/verify-email?token={verify_token}"

    # Send email SAFELY (no crash)
    try:
        send_verification_email(current_app, email, verify_link)
    except Exception as e:
        print("Email send failed:", e)
        # still allow signup to succeed

    return jsonify({
        "status": "success",
        "message": "Signup successful. Please verify your email."
    })


# -------------------------
# LOGIN
# -------------------------
def login_user():
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    if not email or not password:
        return jsonify({
            "status": "error",
            "message": "Email and password required"
        }), 400

    user = get_user_by_email(email)
    if not user:
        return jsonify({
            "status": "error",
            "message": "Email not found"
        }), 404

    name, hashed, verified = user

    if not verified:
        return jsonify({
            "status": "error",
            "message": "Please verify your email"
        }), 403

    if not check_password_hash(hashed, password):
        return jsonify({
            "status": "error",
            "message": "Wrong password"
        }), 401

    access = create_access_token(identity=email)
    refresh = create_refresh_token(identity=email)

    insert_refresh_token(email, refresh)

    return jsonify({
        "status": "success",
        "username": name,
        "access_token": access,
        "refresh_token": refresh
    })


# -------------------------
# REFRESH TOKEN
# -------------------------
def refresh_token():
    email = get_jwt_identity()

    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return jsonify({
            "status": "error",
            "message": "Missing refresh token"
        }), 401

    incoming_token = auth_header.split(" ")[1]

    token_row = get_refresh_token(email, incoming_token)
    if not token_row:
        return jsonify({
            "status": "error",
            "message": "Invalid refresh token"
        }), 401

    # rotate token
    delete_refresh_token(incoming_token)

    new_access = create_access_token(identity=email)
    new_refresh = create_refresh_token(identity=email)

    insert_refresh_token(email, new_refresh)

    return jsonify({
        "access_token": new_access,
        "refresh_token": new_refresh
    })
