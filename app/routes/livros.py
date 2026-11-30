from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import db, Livro, Autor, Categoria

livros_bp = Blueprint('livros', __name__)

@livros_bp.route('/')
def listar():
    busca = request.args.get('busca', '')
    if busca:
        livros = Livro.query.filter(
            (Livro.titulo.ilike(f'%{busca}%')) |
            (Livro.isbn.ilike(f'%{busca}%'))
        ).all()
    else:
        livros = Livro.query.all()
    return render_template('livros/lista.html', livros=livros, busca=busca)

@livros_bp.route('/novo', methods=['GET', 'POST'])
def novo():
    if request.method == 'POST':
        titulo = request.form['titulo']
        isbn = request.form.get('isbn')
        ano = request.form.get('ano_publicacao')
        quantidade = int(request.form.get('quantidade_total', 1))
        autor_id = request.form['autor_id']
        categoria_id = request.form['categoria_id']
        
        livro = Livro(
            titulo=titulo,
            isbn=isbn or None,
            ano_publicacao=int(ano) if ano else None,
            quantidade_total=quantidade,
            quantidade_disponivel=quantidade,
            autor_id=autor_id,
            categoria_id=categoria_id
        )
        db.session.add(livro)
        db.session.commit()
        flash('Livro cadastrado com sucesso!', 'success')
        return redirect(url_for('livros.listar'))
    
    autores = Autor.query.all()
    categorias = Categoria.query.all()
    return render_template('livros/form.html', autores=autores, categorias=categorias, livro=None)

@livros_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    livro = Livro.query.get_or_404(id)
    if request.method == 'POST':
        livro.titulo = request.form['titulo']
        livro.isbn = request.form.get('isbn') or None
        ano = request.form.get('ano_publicacao')
        livro.ano_publicacao = int(ano) if ano else None
        # Não altera quantidade aqui para simplicidade; pode ajustar manualmente se necessário
        livro.autor_id = request.form['autor_id']
        livro.categoria_id = request.form['categoria_id']
        
        db.session.commit()
        flash('Livro atualizado com sucesso!', 'success')
        return redirect(url_for('livros.listar'))
    
    autores = Autor.query.all()
    categorias = Categoria.query.all()
    return render_template('livros/form.html', autores=autores, categorias=categorias, livro=livro)

@livros_bp.route('/excluir/<int:id>', methods=['POST'])
def excluir(id):
    livro = Livro.query.get_or_404(id)
    if any(not e.esta_devolvido for e in livro.emprestimos):
        flash('Não é possível excluir um livro com empréstimos ativos.', 'danger')
        return redirect(url_for('livros.listar'))
    
    db.session.delete(livro)
    db.session.commit()
    flash('Livro excluído com sucesso!', 'success')
    return redirect(url_for('livros.listar'))