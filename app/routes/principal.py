from flask import Blueprint, render_template
from app.models import Livro, Autor, Categoria, Leitor, Emprestimo

principal_bp = Blueprint('principal', __name__)

@principal_bp.route('/')
def index():
    return render_template('index.html')

@principal_bp.route('/dashboard')
def dashboard():
    total_livros = Livro.query.count()
    total_autores = Autor.query.count()
    total_leitores = Leitor.query.count()
    emprestimos_ativos = Emprestimo.query.filter(Emprestimo.data_devolucao.is_(None)).count()

    ultimos_emprestimos = Emprestimo.query.order_by(Emprestimo.data_emprestimo.desc()).limit(5).all()
    livros_baixa_disponibilidade = Livro.query.filter(Livro.quantidade_disponivel <= 1).limit(5).all()

    return render_template('dashboard.html',
                           total_livros=total_livros,
                           total_autores=total_autores,
                           total_leitores=total_leitores,
                           emprestimos_ativos=emprestimos_ativos,
                           ultimos_emprestimos=ultimos_emprestimos,
                           livros_baixa_disponibilidade=livros_baixa_disponibilidade)