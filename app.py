
import os
from flask import Flask, jsonify, render_template
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from models import db
from routes.auth import auth_bp
from routes.profile import profile_bp
from routes.routine import routine_bp
from routes.progress import progress_bp


# CREATE FLASK APPLICATION
app = Flask(
    __name__,
    instance_path="/tmp/fitness_health_backend"
)

# CREATE WRITABLE INSTANCE DIRECTORY
os.makedirs(app.instance_path, exist_ok=True)


# DATABASE CONFIGURATION
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fitness.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


# JWT CONFIGURATION
app.config['JWT_SECRET_KEY'] = os.environ.get(
    'JWT_SECRET_KEY',
    'development-only-change-this-secret'
)


# INITIALIZE EXTENSIONS
db.init_app(app)
CORS(app)
jwt = JWTManager(app)


# REGISTER BLUEPRINTS
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(profile_bp, url_prefix='/api')
app.register_blueprint(routine_bp, url_prefix='/api')
app.register_blueprint(progress_bp, url_prefix='/api')


# HOME PAGE
@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')


# HOME PAGE ALIAS
@app.route('/home', methods=['GET'])
def home_page():
    return render_template('index.html')


# HEALTH API
@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "OK",
        "message": "Fitness Health Backend is running"
    }), 200


# LOGIN PAGE
@app.route('/login', methods=['GET'])
def login_page():
    return render_template('login.html')


# REGISTER PAGE
@app.route('/register', methods=['GET'])
def register_page():
    return render_template('register.html')


# DASHBOARD PAGE
@app.route('/dashboard', methods=['GET'])
def dashboard_page():
    return render_template('dashboard_test.html')


# CREATE DATABASE TABLES
with app.app_context():
    db.create_all()


# RUN APPLICATION LOCALLY
if __name__ == '__main__':
    print("\nREGISTERED ROUTES:")
    print(app.url_map)

    app.run(debug=True, port=5000)
