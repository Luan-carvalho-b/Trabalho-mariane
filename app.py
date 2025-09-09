from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'  # Mude para uma chave mais segura em produção

# Configuração do banco de dados SQLAlchemy
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(basedir, "contatos.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo para a tabela de contatos
class Contato(db.Model):
    __tablename__ = 'contatos'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    telefone = db.Column(db.String(20), nullable=True)
    assunto = db.Column(db.String(200), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Contato {self.nome}>'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

@app.route('/enviar_contato', methods=['POST'])
def enviar_contato():
    nome = request.form['nome']
    email = request.form['email']
    telefone = request.form.get('telefone', '')
    assunto = request.form['assunto']
    mensagem = request.form['mensagem']
    
    # Validação básica
    if not nome or not email or not assunto or not mensagem:
        flash('Por favor, preencha todos os campos obrigatórios.', 'error')
        return redirect(url_for('contato'))
    
    # Salvar no banco de dados usando SQLAlchemy
    try:
        novo_contato = Contato(
            nome=nome,
            email=email,
            telefone=telefone,
            assunto=assunto,
            mensagem=mensagem
        )
        
        db.session.add(novo_contato)
        db.session.commit()
        
        flash('Mensagem enviada com sucesso! Entraremos em contato em breve.', 'success')
        return redirect(url_for('contato'))
    
    except Exception as e:
        db.session.rollback()
        flash('Erro ao enviar mensagem. Tente novamente.', 'error')
        return redirect(url_for('contato'))

@app.route('/admin/contatos')
def admin_contatos():
    """Página para visualizar contatos (admin)"""
    try:
        contatos = Contato.query.order_by(Contato.data_criacao.desc()).all()
        return render_template('admin_contatos.html', contatos=contatos)
    
    except Exception as e:
        flash('Erro ao carregar contatos.', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Cria as tabelas se não existirem
    app.run(debug=True)
