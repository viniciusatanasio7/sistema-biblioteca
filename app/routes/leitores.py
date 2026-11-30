from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import db, Leitor

leitores_bp = Blueprint('leitores', __name__)

@leitores_bp.route('/')
def listar():
    busca = request.args.get('busca', '')
    if busca:
        leitores = Leitor.query.filter(
            (Leitor.nome.ilike(f'%{busca}%')) |
            (Leitor.email.ilike(f'%{busca}%'))
        ).all()
    else:
        leitores = Leitor.query.all()
    return render_template('leitores/lista.html', leitores=leitores, busca=busca)

@leitores_bp.route('/novo', methods=['GET', 'POST'])
def novo():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form.get('email')
        telefone = request.form.get('telefone')
        
        leitor = Leitor(nome=nome, email=email or None, telefone=telefone)
        db.session.add(leitor)
        db.session.commit()
        flash('Leitor cadastrado com sucesso!', 'success')
        return redirect(url_for('leitores.listar'))
    
    return render_template('leitores/form.html', leitor=None)

@leitores_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    leitor = Leitor.query.get_or_404(id)
    if request.method == 'POST':
        leitor.nome = request.form['nome']
        leitor.email = request.form.get('email') or None
        leitor.telefone = request.form.get('telefone')
        db.session.commit()
        flash('Leitor atualizado com sucesso!', 'success')
        return redirect(url_for('leitores.listar'))
    
    return render_template('leitores/form.html', leitor=leitor)

@leitores_bp.route('/excluir/<int:id>', methods=['POST'])
def excluir(id):
    leitor = Leitor.query.get_or_404(id)
    if any(not e.esta_devolvido for e in leitor.emprestimos):
        flash('Não é possível excluir um leitor com empréstimos ativos.', 'danger')
        return redirect(url_for('leitores.listar'))
    
    db.session.delete(leitor)
    db.session.commit()
    flash('Leitor excluído com sucesso!', 'success')
    return redirect(url_for('leitores.listar'))