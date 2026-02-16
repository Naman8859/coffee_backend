from flask import Blueprint
from flask_jwt_extended import jwt_required
from controllers.session_check_controller import sessionCheck

session_bp = Blueprint("sessioncheck", __name__)
session_bp.route("/session-check", methods= ["GET"])(jwt_required(sessionCheck))