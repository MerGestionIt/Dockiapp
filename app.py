import os
from flask import Flask
from layers.presentation.routes_main import main_bp
from layers.presentation.routes_digitize import digitize_bp
from layers.presentation.routes_form import form_bp
from layers.presentation.routes_skills import skills_bp
from layers.presentation.routes_rules import rules_bp
from layers.presentation.routes_agents import agents_bp

def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))
    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "templates"),
        static_folder=os.path.join(base_dir, "static")
    )

    app.secret_key = "dockiapp_secret_key_local_dev"

    # Registrar Blueprints de la Capa de Presentación
    app.register_blueprint(main_bp)
    app.register_blueprint(digitize_bp)
    app.register_blueprint(form_bp)
    app.register_blueprint(skills_bp)
    app.register_blueprint(rules_bp)
    app.register_blueprint(agents_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=True)
