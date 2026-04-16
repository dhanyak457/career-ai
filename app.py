from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from database import db
import os

def create_app():
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app = Flask(__name__, static_folder=BASE_DIR, static_url_path="")
    CORS(app, origins=["*"])

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(BASE_DIR,'career_guidance.db')}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "career-ai-secret-key-2024"
    app.config["JWT_SECRET_KEY"] = "career-ai-jwt-2024"
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = False

    db.init_app(app)
    JWTManager(app)

    from auth_routes import auth_bp
    from career_routes import career_bp
    from quiz_routes import quiz_bp
    from mentor_routes import mentor_bp
    from bookmark_routes import bookmark_bp
    from skill_routes import skill_bp
    from dashboard_routes import dashboard_bp
    from chatbot_routes import chatbot_bp

    app.register_blueprint(auth_bp,       url_prefix="/api/auth")
    app.register_blueprint(career_bp,     url_prefix="/api/careers")
    app.register_blueprint(quiz_bp,       url_prefix="/api/quiz")
    app.register_blueprint(mentor_bp,     url_prefix="/api/mentors")
    app.register_blueprint(bookmark_bp,   url_prefix="/api/bookmarks")
    app.register_blueprint(skill_bp,      url_prefix="/api/skills")
    app.register_blueprint(dashboard_bp,  url_prefix="/api/dashboard")
    app.register_blueprint(chatbot_bp,    url_prefix="/api/chatbot")

    @app.route("/")
    def serve_index():
        return send_from_directory(BASE_DIR, "index.html")

    @app.route('/<path:path>')
    def serve_file(path):
        if path.startswith('api/'):
            return app.send_static_file(path)
        return send_from_directory(BASE_DIR, path)

    with app.app_context():
        db.create_all()
        from seed import seed_all
        seed_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
