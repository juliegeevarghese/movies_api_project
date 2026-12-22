from flask import Flask
from config import DevelopmentConfig
from flask_migrate import Migrate
from .extensions import db
from .movies_routes import movies_bp
from .models import Movie


def create_app(config_name="development"):
    app = Flask(__name__)
    if config_name == 'development':
        app.config.from_object(DevelopmentConfig)
    db.init_app(app)
    Migrate(app, db)
    app.register_blueprint(movies_bp)
    return app