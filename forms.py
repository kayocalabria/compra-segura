from flask_wtf import FlaskForm
from wtforms import FloatField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, NumberRange, ValidationError


# formulário do verificador de loja
class LojaForm(FlaskForm):
    endereco = StringField("Endereço da loja", validators=[
        DataRequired(message="Informe o endereço da loja."),
        Length(max=200),
    ])
    enviar = SubmitField("Verificar endereço")


# formulário do verificador de promoção
class PromocaoForm(FlaskForm):
    produto = StringField("Nome do produto", validators=[
        DataRequired(message="Informe o nome do produto."),
        Length(max=100),
    ])
    preco_anterior = FloatField("Preço anterior", validators=[
        DataRequired(message="Informe o preço anterior."),
        NumberRange(min=0.01, message="O preço precisa ser maior que zero."),
    ])
    preco_promocional = FloatField("Preço promocional", validators=[
        DataRequired(message="Informe o preço promocional."),
        NumberRange(min=0.01, message="O preço precisa ser maior que zero."),
    ])
    enviar = SubmitField("Calcular desconto")

    # se o preço novo não é menor, não é desconto
    def validate_preco_promocional(self, campo):
        if self.preco_anterior.data and campo.data and campo.data >= self.preco_anterior.data:
            raise ValidationError("O preço promocional não é menor que o preço anterior, então não é um desconto.")


# formulário de contato da página sobre
class ContatoForm(FlaskForm):
    nome = StringField("Nome", validators=[
        DataRequired(message="Informe seu nome."),
        Length(max=100),
    ])
    email = StringField("E-mail", validators=[
        DataRequired(message="Informe seu e-mail."),
        Email(message="Informe um e-mail válido."),
        Length(max=120),
    ])
    mensagem = TextAreaField("Mensagem", validators=[
        DataRequired(message="Escreva uma mensagem."),
    ])
    enviar = SubmitField("Enviar mensagem")
