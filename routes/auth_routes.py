from flask import Blueprint
from flask_jwt_extended import jwt_required
from controllers.auth_controller import *

auth_bp = Blueprint("auth", __name__)
auth_bp.route("/signup", methods=["POST"])(signup)
auth_bp.route("/login", methods=["POST"])(login_user)
auth_bp.route("/refresh", methods=["POST"])(
    jwt_required(refresh=True)(refresh_token)
)
