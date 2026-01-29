# Arquitetura do Sistema - Lemetur

## Visão Geral

Sistema de gerenciamento de excursões desenvolvido com arquitetura cliente-servidor:

- **Backend**: Python + Flask + SQLAlchemy
- **Frontend**: HTML5 + CSS3 + JavaScript (Vanilla)
- **Banco de Dados**: SQLite (migração para PostgreSQL/MySQL possível)

## Estrutura de Diretórios

```
projeto base de dados/
├── backend/
│   ├── api/                    # Endpoints da API REST
│   ├── database/               # Modelos e configuração do BD
│   │   ├── __init__.py
│   │   ├── database.py        # Configuração SQLAlchemy
│   │   ├── models.py          # Modelos de dados
│   │   └── init_db.py         # Script de inicialização
│   ├── config.py              # Configurações gerais
│   └── __init__.py
├── frontend/
│   ├── css/
│   │   └── styles.css         # Estilos globais
│   ├── js/
│   │   ├── app.js             # Aplicação principal
│   │   ├── clientes.js        # Gerenciamento de clientes
│   │   └── excursoes.js       # Gerenciamento de excursões
│   └── index.html             # Página principal
├── docs/                       # Documentação
├── .env.example               # Exemplo de variáveis de ambiente
├── .gitignore                 # Arquivos ignorados pelo Git
├── requirements.txt           # Dependências Python
└── README.md                  # Documentação principal
```

## Fluxo de Dados

```
Frontend (Browser)
    ↓ HTTP Request
API REST (Flask)
    ↓ ORM
Database (SQLAlchemy)
    ↓ SQL
SQLite/PostgreSQL
```

## Camadas da Aplicação

### 1. Camada de Apresentação (Frontend)
- Interface web responsiva
- Comunicação via API REST
- Gerenciamento de estados no cliente
- Validação de formulários

### 2. Camada de Aplicação (Backend API)
- Endpoints RESTful
- Validação de dados
- Lógica de negócio
- Autenticação/Autorização (futuro)

### 3. Camada de Dados (Database)
- Modelos ORM (SQLAlchemy)
- Relacionamentos entre entidades
- Migrations (futuro)
- Backup e recovery (futuro)

## Tecnologias Utilizadas

### Backend
- **Python 3.8+**: Linguagem principal
- **Flask**: Framework web
- **SQLAlchemy**: ORM para banco de dados
- **Flask-CORS**: Suporte a CORS

### Frontend
- **HTML5**: Estrutura semântica
- **CSS3**: Estilização e responsividade
- **JavaScript ES6+**: Lógica da aplicação
- **Fetch API**: Comunicação com backend

### Banco de Dados
- **SQLite**: Desenvolvimento
- **PostgreSQL/MySQL**: Produção (futuro)

## Segurança

### Implementado
- Validação de entrada básica
- CORS configurável

### A Implementar
- Autenticação JWT
- Criptografia de senhas
- Rate limiting
- HTTPS obrigatório em produção
- Sanitização de inputs SQL injection

## Escalabilidade

### Atual
- Arquitetura monolítica
- SQLite (single-file)
- Sessões stateless

### Futuro
- Migração para PostgreSQL
- Cache (Redis)
- Load balancing
- Microserviços (se necessário)
