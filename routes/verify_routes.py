from flask import Blueprint
from controllers.verify_controller import verify_email

verify_bp = Blueprint("verify", __name__)
verify_bp.route("/verify-email")(verify_email)
