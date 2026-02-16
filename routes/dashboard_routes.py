from flask import Blueprint
from flask_jwt_extended import jwt_required
from controllers.dashboard_controller import *

dashboard_bp = Blueprint("dashboard", __name__)
dashboard_bp.route("/dashboard")(jwt_required()(dashboard))
dashboard_bp.route("/session-check")(jwt_required()(session_check))
