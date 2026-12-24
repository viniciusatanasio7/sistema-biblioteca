from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime, date
from app.models import db, Emprestimo, Livro, Leitor

emprestimos_bp = Blueprint('emprestimos', __name__)

@emprestimos_bp.route('/')
def listar():
    filtro = request.args.get('filtro', 'ativos')
    busca = request.args.get('busca', '').strip()

    consulta = Emprestimo.query.join(Livro)

    if filtro == 'todos':
        pass
    elif filtro == 'devolvidos':
        consulta = consulta.filter(Emprestimo.data_devolucao.isnot(None))
    else:
        filtro = 'ativos'
        consulta = consulta.filter(Emprestimo.data_devolucao.is_(None))

    if busca:
        consulta = consulta.filter(Livro.titulo.ilike(f'%{busca}%'))

    emprestimos = consulta.order_by(Emprestimo.data_emprestimo.desc()).all()

    return render_template(
        'emprestimos/lista.html',
        emprestimos=emprestimos,
        filtro=filtro,
        busca=busca,
    )

@emprestimos_bp.route('/novo', methods=['GET', 'POST'])
def novo():
    if request.method == 'POST':
        livro_id = request.form['livro_id']
        leitor_id = request.form['leitor_id']
        data_prevista = request.form['data_devolucao_prevista']
        
        livro = Livro.query.get_or_404(livro_id)
        if livro.quantidade_disponivel <= 0:
            flash('Este livro não possui exemplares disponíveis.', 'danger')
            return redirect(url_for('emprestimos.novo'))
        
        emprestimo = Emprestimo(
            livro_id=livro_id,
            leitor_id=leitor_id,
            data_devolucao_prevista=datetime.strptime(data_prevista, '%Y-%m-%d').date()
        )
        livro.quantidade_disponivel -= 1
        
        db.session.add(emprestimo)
        db.session.commit()
        flash('Empréstimo registrado com sucesso!', 'success')
        return redirect(url_for('emprestimos.listar'))
    
    livros = Livro.query.filter(Livro.quantidade_disponivel > 0).all()
    leitores = Leitor.query.all()
    return render_template('emprestimos/form_emprestimo.html', livros=livros, leitores=leitores)

@emprestimos_bp.route('/devolver/<int:id>', methods=['POST'])
def devolver(id):
    emprestimo = Emprestimo.query.get_or_404(id)
    if emprestimo.esta_devolvido:
        flash('Este empréstimo já foi devolvido.', 'warning')
        return redirect(url_for('emprestimos.listar'))
    
    emprestimo.data_devolucao = datetime.utcnow()
    emprestimo.livro.quantidade_disponivel += 1
    
    db.session.commit()
    flash('Devolução registrada com sucesso!', 'success')
    return redirect(url_for('emprestimos.listar'))

@emprestimos_bp.route('/historico')
def historico():
    emprestimos = Emprestimo.query.order_by(Emprestimo.data_emprestimo.desc()).all()
    return render_template('emprestimos/historico.html', emprestimos=emprestimos)