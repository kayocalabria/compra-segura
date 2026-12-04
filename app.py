import logging
import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

from forms import ContatoForm, LojaForm, PromocaoForm
from models import MensagemContato, VerificacaoLoja, VerificacaoPromocao, db

# lê as variáveis do arquivo .env
load_dotenv()

# pasta onde o app está, usada para montar os caminhos
PASTA = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)

# configurações vindas do .env (com um valor padrão para rodar sem ele)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "chave-de-desenvolvimento")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "sqlite:///" + os.path.join(PASTA, "compra_segura.db")
)

# log: grava no arquivo logs/app.log e também mostra no terminal
os.makedirs(os.path.join(PASTA, "logs"), exist_ok=True)
arquivo_log = logging.FileHandler(os.path.join(PASTA, "logs", "app.log"), encoding="utf-8")
arquivo_log.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
app.logger.addHandler(arquivo_log)
app.logger.setLevel(os.getenv("LOG_LEVEL", "DEBUG"))

# liga o banco ao app e cria as tabelas se ainda não existirem
db.init_app(app)
with app.app_context():
    db.create_all()


# registra no log toda página acessada
@app.before_request
def registrar_acesso():
    app.logger.debug("%s %s", request.method, request.path)


# página inicial
@app.route("/")
def inicio():
    return render_template("index.html")


# verificador de loja
@app.route("/verificar-loja", methods=["GET", "POST"])
def verificar_loja():
    form = LojaForm()
    verificacao = None

    # só entra aqui se o formulário foi enviado e passou na validação
    if form.validate_on_submit():
        verificacao = VerificacaoLoja(endereco=form.endereco.data)
        db.session.add(verificacao)
        db.session.commit()
        app.logger.info("Loja verificada: %s", verificacao.endereco)
    elif form.errors:
        app.logger.warning("Formulário de loja inválido: %s", form.errors)

    return render_template("verificar_loja.html", form=form, verificacao=verificacao)


# verificador de promoção
@app.route("/verificar-promocao", methods=["GET", "POST"])
def verificar_promocao():
    form = PromocaoForm()
    promocao = None

    if form.validate_on_submit():
        promocao = VerificacaoPromocao(
            produto=form.produto.data,
            preco_anterior=form.preco_anterior.data,
            preco_promocional=form.preco_promocional.data,
        )
        db.session.add(promocao)
        db.session.commit()
        app.logger.info("Promoção analisada: %s (%.0f%% de desconto)", promocao.produto, promocao.desconto)
    elif form.errors:
        app.logger.warning("Formulário de promoção inválido: %s", form.errors)

    return render_template("verificar_promocao.html", form=form, promocao=promocao)


# página de dicas de segurança
@app.route("/educacao")
def educacao():
    return render_template("educacao.html")


# página sobre, com o formulário de contato
@app.route("/sobre", methods=["GET", "POST"])
def sobre():
    form = ContatoForm()

    if form.validate_on_submit():
        mensagem = MensagemContato(nome=form.nome.data, email=form.email.data, mensagem=form.mensagem.data)
        db.session.add(mensagem)
        db.session.commit()
        app.logger.info("Mensagem de contato recebida de %s", mensagem.nome)

        # mostra o aviso e volta para a página com o formulário limpo
        flash("Mensagem enviada! Obrigado pelo contato, " + mensagem.nome + ".")
        return redirect(url_for("sobre"))
    elif form.errors:
        app.logger.warning("Formulário de contato inválido: %s", form.errors)

    return render_template("sobre.html", form=form)


# lista as últimas consultas salvas no banco
@app.route("/historico")
def historico():
    lojas = VerificacaoLoja.query.order_by(VerificacaoLoja.id.desc()).limit(10).all()
    promocoes = VerificacaoPromocao.query.order_by(VerificacaoPromocao.id.desc()).limit(10).all()
    return render_template("historico.html", lojas=lojas, promocoes=promocoes)


# página para endereço que não existe
@app.errorhandler(404)
def pagina_nao_encontrada(erro):
    app.logger.warning("Página não encontrada: %s", request.path)
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
