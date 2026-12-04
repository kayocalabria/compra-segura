from datetime import datetime

from flask_sqlalchemy import SQLAlchemy

# objeto do banco, ligado ao app no app.py
db = SQLAlchemy()


# guarda cada loja que o usuário pediu para verificar
class VerificacaoLoja(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    endereco = db.Column(db.String(200), nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.now)


# guarda cada promoção analisada, já com o desconto calculado
class VerificacaoPromocao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    produto = db.Column(db.String(100), nullable=False)
    preco_anterior = db.Column(db.Float, nullable=False)
    preco_promocional = db.Column(db.Float, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.now)

    # valor economizado em reais
    @property
    def economia(self):
        return self.preco_anterior - self.preco_promocional

    # desconto em porcentagem
    @property
    def desconto(self):
        return self.economia / self.preco_anterior * 100


# guarda as mensagens enviadas pelo formulário de contato
class MensagemContato(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.now)
