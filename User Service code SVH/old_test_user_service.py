# # test_user_service.py - Standalone launcher for User Service

# import sys
# import os
# sys.path.append(os.path.join(os.path.dirname(__file__), "User Service code SVH"))

# from flask import Flask
# from app.routes.user_routes import user_bp
# from app.routes.config_routes import config_bp

# # Initialize the Flask application
# app = Flask(__name__)

# # Register blueprints
# app.register_blueprint(user_bp) 
# app.register_blueprint(config_bp)

# @app.route("/")
# def index():
#     """A simple index route to confirm the app is running."""
#     return "User Service is running!"

# if __name__ == '__main__':
#     print("Starting User Service on http://localhost:5000")
#     app.run(host='0.0.0.0', port=5000, debug=True)
