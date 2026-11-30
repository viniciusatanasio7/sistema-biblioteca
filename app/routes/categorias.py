from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import db, Categoria

categorias_bp = Blueprint('categorias', __name__)

@categorias_bp.route('/')
def listar():
    busca = request.args.get('busca', '')
    if busca:
        categorias = Categoria.query.filter(Categoria.nome.ilike(f'%{busca}%')).all()
    else:
        categorias = Categoria.query.all()
    return render_template('categorias/lista.html', categorias=categorias, busca=busca)

@categorias_bp.route('/novo', methods=['GET', 'POST'])
def novo():
    if request.method == 'POST':
        nome = request.form['nome']
        
        if Categoria.query.filter_by(nome=nome).first():
            flash('Esta categoria já existe.', 'danger')
            return redirect(url_for('categorias.novo'))
        
        categoria = Categoria(nome=nome)
        db.session.add(categoria)
        db.session.commit()
        flash('Categoria cadastrada com sucesso!', 'success')
        return redirect(url_for('categorias.listar'))
    
    return render_template('categorias/form.html', categoria=None)

@categorias_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    categoria = Categoria.query.get_or_404(id)
    if request.method == 'POST':
        categoria.nome = request.form['nome']
        db.session.commit()
        flash('Categoria atualizada com sucesso!', 'success')
        return redirect(url_for('categorias.listar'))
    
    return render_template('categorias/form.html', categoria=categoria)

@categorias_bp.route('/excluir/<int:id>', methods=['POST'])
def excluir(id):
    categoria = Categoria.query.get_or_404(id)
    if categoria.livros:
        flash('Não é possível excluir uma categoria que possui livros.', 'danger')
        return redirect(url_for('categorias.listar'))
    
    db.session.delete(categoria)
    db.session.commit()
    flash('Categoria excluída com sucesso!', 'success')
    return redirect(url_for('categorias.listar'))