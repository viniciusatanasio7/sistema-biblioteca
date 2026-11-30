from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import db, Autor

autores_bp = Blueprint('autores', __name__)

@autores_bp.route('/')
def listar():
    busca = request.args.get('busca', '')
    if busca:
        autores = Autor.query.filter(Autor.nome.ilike(f'%{busca}%')).all()
    else:
        autores = Autor.query.all()
    return render_template('autores/lista.html', autores=autores, busca=busca)

@autores_bp.route('/novo', methods=['GET', 'POST'])
def novo():
    if request.method == 'POST':
        nome = request.form['nome']
        biografia = request.form.get('biografia')
        
        autor = Autor(nome=nome, biografia=biografia)
        db.session.add(autor)
        db.session.commit()
        flash('Autor cadastrado com sucesso!', 'success')
        return redirect(url_for('autores.listar'))
    
    return render_template('autores/form.html', autor=None)

@autores_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    autor = Autor.query.get_or_404(id)
    if request.method == 'POST':
        autor.nome = request.form['nome']
        autor.biografia = request.form.get('biografia')
        db.session.commit()
        flash('Autor atualizado com sucesso!', 'success')
        return redirect(url_for('autores.listar'))
    
    return render_template('autores/form.html', autor=autor)

@autores_bp.route('/excluir/<int:id>', methods=['POST'])
def excluir(id):
    autor = Autor.query.get_or_404(id)
    if autor.livros:
        flash('Não é possível excluir um autor que possui livros cadastrados.', 'danger')
        return redirect(url_for('autores.listar'))
    
    db.session.delete(autor)
    db.session.commit()
    flash('Autor excluído com sucesso!', 'success')
    return redirect(url_for('autores.listar'))