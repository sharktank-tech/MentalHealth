from flask import Flask, render_template
from dotenv import load_dotenv
import os
from config import Config
from web.extensions import db, login_manager

# ========== Carregar variáveis de ambiente ==================
load_dotenv()

# =========== Função de criação do app =============
def create_app():
    app = Flask(
        __name__,
        static_folder="static",
        template_folder="templates"
    )

    # ======= Carregar configurações =======
    app.config.from_object(Config)

    # ======= Inicializar extensões =======
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Por favor, faça login para acessar.'

    from web.models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ======== Registrar blueprints ==========
    from web.views.routers import main_blueprint
    from web.auth import auth_blueprint
    app.register_blueprint(main_blueprint)
    app.register_blueprint(auth_blueprint)

    # ======== Criar tabelas ==========
    with app.app_context():
        db.create_all()

    # ======== Tratamento de erros ==========
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template("erros/404.html"), 404

    @app.errorhandler(500)
    def internal_error(error):
        return render_template("erros/500.html"), 500

    return app
