# Compra Segura 

Aplicação Web feita com Flask a partir do site do Trabalho 1. Ajuda o consumidor a verificar lojas,
analisar promoções e aprender a reconhecer golpes em compras on-line.

## Grupo

**Nome do grupo:** Compra Segura

| Componente | Tarefas na implementação |
|---|---|
| Gabriel Trindade | Models e banco de dados (`models.py`): `VerificacaoLoja`, `VerificacaoPromocao` e `MensagemContato`; página de histórico (`templates/historico.html`) |
| Kayo Calábria | Configuração do app (`app.py`): rotas, `.env` com python-dotenv, log, página 404; publicação no PythonAnywhere |
| João Vitor Seigarro | Formulários com Flask-WTF (`forms.py`) e suas validações; templates com formulário (`macros.html`, `verificar_loja.html`, `verificar_promocao.html`, `sobre.html`) |
| Bruno Cabo | Conversão das páginas HTML em templates Jinja2 (`base.html`, `index.html`, `educacao.html`) e arquivos estáticos (`static/`) |

O grupo desenvolveu o código em conjunto, em sessões de programação em tempo real com a extensão
Live Share do VS Code. Nessas sessões o código fica no computador de quem abre a sessão, por isso os
commits aparecem concentrados em uma única conta do GitHub.

**Aplicação no PythonAnywhere:** https://kayocalabria.pythonanywhere.com

## Requisitos do trabalho

| Requisito | Onde está |
|---|---|
| 5 rotas, no mínimo | 6 rotas em `app.py`: `/`, `/verificar-loja`, `/verificar-promocao`, `/educacao`, `/sobre`, `/historico` |
| 3 models, no mínimo | `models.py`: `VerificacaoLoja`, `VerificacaoPromocao`, `MensagemContato` |
| 2 forms, no mínimo | `forms.py`: `LojaForm`, `PromocaoForm`, `ContatoForm` |
| Log para debug | `app.py` grava em `logs/app.log` e no terminal |

## Organização da aplicação

```
compra-segura/
├── app.py              # cria o app, lê o .env, liga o banco e o log, e define as rotas
├── models.py           # tabelas do banco (SQLAlchemy)
├── forms.py            # formulários e validações (Flask-WTF)
├── requirements.txt    # bibliotecas usadas
├── .env.example        # modelo do arquivo .env (chave secreta, banco, nível do log)
├── templates/          # páginas HTML com Jinja2
│   ├── base.html               # menu e rodap, usados por todas as páginas
│   ├── macros.html             # macro que desenha um campo de formulário com seus erros
│   ├── index.html              # página inicial
│   ├── verificar_loja.html     # formulário do verificador de loja e resultado
│   ├── verificar_promocao.html # formulário do verificador de promoção e resultado
│   ├── educacao.html           # dicas de segurança
│   ├── sobre.html              # sobre o projeto e formulário de contato
│   ├── historico.html          # últimas lojas e promoções verificadas
│   └── 404.html                # página de endereço inexistente
├── static/
│   ├── css/estilo.css  # estilos do site
│   └── img/            # imagens das páginas
├── logs/app.log        # criado ao rodar o app (não vai para o GitHub)
└── compra_segura.db    # banco SQLite, criado ao rodar o app (não vai para o GitHub)
```

### Como as partes se ligam

1. O navegador acessa uma rota definida em `app.py`.
2. Se a página tem formulário, a rota cria o form de `forms.py`. Quando ele é enviado e passa na
   validação, a rota salva um registro usando um model de `models.py`.
3. A rota devolve um template de `templates/`, que herda o menu e o rodapé de `base.html`.
4. Cada acesso e cada envio de formulário fica registrado em `logs/app.log`.

### Rotas

| Rota | Métodos | O que faz |
|---|---|---|
| `/` | GET | Página inicial |
| `/verificar-loja` | GET, POST | Recebe o endereço de uma loja, salva a consulta e mostra os cuidados a tomar |
| `/verificar-promocao` | GET, POST | Recebe produto e preços, calcula desconto e economia e salva a análise |
| `/educacao` | GET | Dicas de segurança |
| `/sobre` | GET, POST | Sobre o projeto e formulário de contato, que salva a mensagem |
| `/historico` | GET | Mostra as 10 últimas lojas e promoções verificadas |

## Como rodar no computador

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
flask --app app run --debug
```

Depois abra http://127.0.0.1:5000. O banco e a pasta de log são criados sozinhos na primeira vez.

## Guia do usuário

**Menu.** No topo de todas as páginas: Início, Serviços (Verificar loja, Verificar promoção,
Educação), Dicas, Histórico e Sobre.

**Verificar uma loja.** Em *Serviços > Verificar loja*, digite o endereço do site (por exemplo
`www.nomeloja.com.br`) e clique em **Verificar endereço**. Aparece um resultado com os cuidados a
tomar antes de comprar. A consulta fica salva no histórico. Se o campo ficar vazio, o site avisa.

**Verificar uma promoção.** Em *Serviços > Verificar promoção*, informe o nome do produto, o preço
anterior e o preço promocional e clique em **Calcular desconto**. O site mostra a porcentagem de
desconto e quanto você economiza. Se o preço promocional não for menor que o anterior, o site avisa
que não é um desconto e nada é salvo.

**Dicas.** A página *Dicas* (ou *Educação*) reúne orientações sobre links, pagamentos e sinais de
golpe.

**Histórico.** Mostra as últimas 10 lojas verificadas e as últimas 10 promoções analisadas, com a
data de cada uma.

**Contato.** No fim da página *Sobre*, preencha nome, e-mail e mensagem e clique em
**Enviar mensagem**. A mensagem fica salva no banco e aparece um aviso de envio. Campos vazios ou
e-mail inválido mostram um erro abaixo do campo.

> Este site tem finalidade acadêmica. As análises são simulações e não garantem que uma loja ou
> promoção seja segura.
