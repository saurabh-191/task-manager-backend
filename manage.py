from os import environ
from app import create_app
from app.extensions import db, migrate
from flask.cli import FlaskGroup

app = create_app()
cli = FlaskGroup(create_app=create_app)

@cli.command("run")
def run():
    app.run(host="0.0.0.0", port=5000, debug=app.config.get("DEBUG", False))

if __name__ == '__main__':
    cli()
