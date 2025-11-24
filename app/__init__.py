from flask import Flask
from .config import Config
from .extensions import db, migrate, cors


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.from_object(Config)

    # init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app, resources={r"/api/*": {"origins": app.config.get('CORS_ORIGINS')}})

    # register blueprints
    from .routes.columns import bp as columns_bp
    from .routes.tasks import bp as tasks_bp
    from .routes.comments import bp as comments_bp
    from .routes.worklogs import bp as worklogs_bp

    app.register_blueprint(columns_bp, url_prefix='/api/columns')
    app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
    app.register_blueprint(comments_bp, url_prefix='/api/tasks')
    app.register_blueprint(worklogs_bp, url_prefix='/api/tasks')

    return app
