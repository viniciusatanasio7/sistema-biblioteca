from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Autor(db.Model):
    __tablename__ = 'autores'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=False)
    biografia = db.Column(db.Text)
    
    livros = db.relationship('Livro', backref='autor', lazy=True)
    
    def __repr__(self):
        return f'<Autor {self.nome}>'

class Categoria(db.Model):
    __tablename__ = 'categorias'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    
    livros = db.relationship('Livro', backref='categoria', lazy=True)
    
    def __repr__(self):
        return f'<Categoria {self.nome}>'

class Livro(db.Model):
    __tablename__ = 'livros'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    isbn = db.Column(db.String(13), unique=True)
    ano_publicacao = db.Column(db.Integer)
    quantidade_total = db.Column(db.Integer, default=1, nullable=False)
    quantidade_disponivel = db.Column(db.Integer, default=1, nullable=False)
    
    autor_id = db.Column(db.Integer, db.ForeignKey('autores.id'), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey('categorias.id'), nullable=False)
    
    emprestimos = db.relationship('Emprestimo', backref='livro', lazy=True)
    
    def __repr__(self):
        return f'<Livro {self.titulo}>'

class Leitor(db.Model):
    __tablename__ = 'leitores'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(120), unique=True)
    telefone = db.Column(db.String(20))
    
    emprestimos = db.relationship('Emprestimo', backref='leitor', lazy=True)
    
    def __repr__(self):
        return f'<Leitor {self.nome}>'

class Emprestimo(db.Model):
    __tablename__ = 'emprestimos'
    
    id = db.Column(db.Integer, primary_key=True)
    data_emprestimo = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    data_devolucao_prevista = db.Column(db.Date, nullable=False)
    data_devolucao = db.Column(db.DateTime, nullable=True)
    
    livro_id = db.Column(db.Integer, db.ForeignKey('livros.id'), nullable=False)
    leitor_id = db.Column(db.Integer, db.ForeignKey('leitores.id'), nullable=False)
    
    @property
    def esta_devolvido(self):
        return self.data_devolucao is not None
    
    def __repr__(self):
        return f'<Emprestimo {self.id} - Livro {self.livro_id}>'