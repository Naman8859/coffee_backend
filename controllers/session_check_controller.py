from flask import jsonify
from flask_jwt_extended import get_jwt_identity

def sessionCheck():
    return jsonify({
        "status":"valid",
        "email":get_jwt_identity()
    })