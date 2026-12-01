Sistema de Gerenciamento de Biblioteca

Sistema web simples para gerenciamento de uma biblioteca, desenvolvido com Flask e SQLite. Projeto criado para compor portfólio de desenvolvedor Python júnior.

---------- Funcionalidades ----------

Cadastro, edição, exclusão e busca de livros, autores, categorias e leitores.

Registro de empréstimos e devoluções.

Controle da quantidade disponível dos livros.

Histórico de empréstimos.

Painel inicial com resumo das informações.

---------- Tecnologias ----------

Python 3

Flask

Flask-SQLAlchemy

SQLite

Bootstrap 5

HTML, CSS e JavaScript

---------- Como rodar ----------

Clone o repositório:

git clone https://github.com/viniciusatanasio7/sistema-biblioteca.git

Entre na pasta do projeto:

cd sistema-biblioteca

Crie e ative o ambiente virtual:

Usando Windows: Crie o ambiente virtual com o comando "py -m venv venv", depois ative com o comando "venv\Scripts\activate"

Usando Linux/macOS: Crie o ambiente virtual com o comando "python3 -m venv venv", depois ative com o comando "source venv/bin/activate"

Instale as dependências:

pip install -r requirements.txt

Execute o projeto:

python run.py

Acesse pelo navegador:

http://localhost:5000

O banco de dados é criado automaticamente na primeira execução.

---------- Como testar ----------

Cadastre algumas categorias e autores.

Cadastre livros e defina a quantidade de exemplares.

Cadastre leitores.

Faça um empréstimo e depois a devolução.

Teste as buscas e consulte o histórico de empréstimos.

Verifique se o sistema impede excluir registros que possuem dependências.