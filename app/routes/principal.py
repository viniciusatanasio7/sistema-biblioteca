from flask import Blueprint, render_template
from app.models import Livro, Autor, Categoria, Leitor, Emprestimo

principal_bp = Blueprint('principal', __name__)

@principal_bp.route('/')
def index():
    total_livros = Livro.query.count()
    total_autores = Autor.query.count()
    total_categorias = Categoria.query.count()
    total_leitores = Leitor.query.count()
    emprestimos_ativos = Emprestimo.query.filter(Emprestimo.data_devolucao.is_(None)).count()
    
    return render_template('index.html',
                           total_livros=total_livros,
                           total_autores=total_autores,
                           total_categorias=total_categorias,
                           total_leitores=total_leitores,
                           emprestimos_ativos=emprestimos_ativos)