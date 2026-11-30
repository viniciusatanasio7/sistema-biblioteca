from flask import Flask
from app.models import db
import os

def create_app():
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = 'chave-secreta-para-desenvolvimento-apenas'
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, '..', 'biblioteca.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
    
    from app.routes.livros import livros_bp
    from app.routes.autores import autores_bp
    from app.routes.categorias import categorias_bp
    from app.routes.leitores import leitores_bp
    from app.routes.emprestimos import emprestimos_bp
    from app.routes.principal import principal_bp
    
    app.register_blueprint(principal_bp)
    app.register_blueprint(livros_bp, url_prefix='/livros')
    app.register_blueprint(autores_bp, url_prefix='/autores')
    app.register_blueprint(categorias_bp, url_prefix='/categorias')
    app.register_blueprint(leitores_bp, url_prefix='/leitores')
    app.register_blueprint(emprestimos_bp, url_prefix='/emprestimos')
    
    return app