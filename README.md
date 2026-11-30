# Sistema de Gerenciamento de Biblioteca

Sistema web simples para gerenciamento de biblioteca, desenvolvido com Flask e SQLite. Ideal para portfólio de desenvolvedor Python júnior.

## Funcionalidades

- Cadastro, edição, exclusão e busca de:
  - Livros (com controle de quantidade disponível)
  - Autores
  - Categorias
  - Leitores
- Registro de empréstimos e devoluções
- Controle automático de disponibilidade dos livros
- Consulta de histórico de empréstimos
- Painel inicial com resumos

## Tecnologias Utilizadas

- **Python 3**
- **Flask** - Framework web
- **Flask-SQLAlchemy** - ORM para banco de dados
- **SQLite** - Banco de dados
- **Bootstrap 5** - Interface responsiva e limpa
- **HTML/CSS/JavaScript** - Frontend

## Estrutura do Projeto

```
sistema_biblioteca/
├── app/
│   ├── __init__.py          # Configuração da aplicação e registro de blueprints
│   ├── models.py            # Modelos do banco de dados (SQLAlchemy)
│   ├── routes/              # Blueprints com as rotas
│   │   ├── principal.py     # Página inicial
│   │   ├── livros.py        # CRUD de livros
│   │   ├── autores.py       # CRUD de autores
│   │   ├── categorias.py    # CRUD de categorias
│   │   ├── leitores.py      # CRUD de leitores
│   │   └── emprestimos.py   # Empréstimos e histórico
│   ├── templates/           # Templates HTML (Jinja2)
│   │   ├── base.html        # Template base com menu
│   │   ├── index.html       # Página inicial
│   │   └── [entidade]/      # Templates específicos
│   └── static/
│       ├── css/style.css    # Estilos personalizados mínimos
│       └── js/script.js     # JavaScript para confirmações
├── requirements.txt         # Dependências do projeto
├── run.py                   # Arquivo para executar a aplicação
├── .gitignore
└── README.md
```

## Como Executar

### 1. Clone ou baixe o projeto

```bash
# Se estiver usando Git
git clone <url-do-seu-repositorio>
cd sistema_biblioteca
```

### 2. Crie e ative o ambiente virtual

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute a aplicação

```bash
python run.py
```

A aplicação estará disponível em: **http://localhost:5000**

O banco de dados SQLite (`biblioteca.db`) será criado automaticamente na primeira execução.

## Como Testar

1. Acesse http://localhost:5000
2. Cadastre algumas **Categorias** (ex: Romance, Técnico, Infantil)
3. Cadastre alguns **Autores**
4. Cadastre **Livros** (associe autor e categoria, defina quantidade)
5. Cadastre **Leitores**
6. Registre **Empréstimos** (apenas livros disponíveis aparecerão)
7. Observe que a quantidade disponível diminui
8. Registre a **Devolução** e veja a quantidade aumentar
9. Consulte o **Histórico**
10. Teste as buscas e exclusões (o sistema impede exclusão de registros com dependências)

## Boas Práticas Aplicadas

- **Blueprints**: Organização modular das rotas
- **ORM (SQLAlchemy)**: Abstração do banco de dados
- **Separação de responsabilidades**: Models, Routes, Templates
- **Flash messages**: Feedback ao usuário
- **Validação básica**: Impede exclusão de registros relacionados
- **Código em português**: Nomes de variáveis, funções e mensagens em PT-BR
- **Interface limpa**: Bootstrap com design convencional e usável

## Possíveis Melhorias Futuras

- Paginação nas listagens
- Validação mais robusta de formulários
- Relatórios em PDF
- Sistema de autenticação (opcional)
- API REST
- Testes automatizados

## Licença

Este projeto é de código aberto para fins educacionais e de portfólio.