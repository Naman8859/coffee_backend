from flask import jsonify
from flask_jwt_extended import get_jwt_identity
from models.user_model import get_user_name

def dashboard():
    email = get_jwt_identity()
    user = get_user_name(email)

    if not user:
        return jsonify({"msg":"User not found"}),404

    return jsonify({
        "username": user[0],
        "email": email
    })


def session_check():
    return jsonify({"status":"valid"})
