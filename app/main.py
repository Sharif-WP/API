from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app)

    # Import and register blueprints
    from app.routes.books import books_bp
    app.register_blueprint(books_bp)

    return app

app = create_app()
