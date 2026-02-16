from flask import Flask
from flask_jwt_extended import JWTManager
from flask_mail import Mail
from routes.auth_routes import auth_bp
from routes.dashboard_routes import dashboard_bp
from routes.verify_routes import verify_bp
from routes.item_routes import item_bp
from services.mail import mail

app = Flask(__name__)

# JWT
app.config["JWT_SECRET_KEY"] = "my-secret-key"

# MAIL CONFIG
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = "namansinghchauhan6376@gmail.com"
app.config["MAIL_PASSWORD"] = "ebpu iweh lgdm ufgi"
app.config["MAIL_DEFAULT_SENDER"] = "namansinghchauhan6376@gmail.com"
app.config["JWT_ALGORITHM"] = "HS256"
app.config["JWT_TOKEN_LOCATION"] = ["headers"]



JWTManager(app)
mail.init_app(app)

app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(dashboard_bp)
app.register_blueprint(verify_bp)
app.register_blueprint(item_bp)

