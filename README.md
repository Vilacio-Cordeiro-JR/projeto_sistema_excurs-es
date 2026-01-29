# Sistema de Gerenciamento de Excursões - Lemetur

Sistema completo para gerenciamento de clientes, excursões e reservas.

## 📋 Sobre o Projeto

Sistema web para gerenciamento de excursões que permite:
- Cadastro e gerenciamento de clientes
- Criação de padrões de excursões reutilizáveis
- Gerenciamento de excursões específicas com datas
- Controle de vagas e participantes
- Gerenciamento de pagamentos e assentos
- Dashboard com estatísticas

## 🚀 Tecnologias

- **Backend**: Python 3.8+, Flask, SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Banco de Dados**: SQLite (dev) / PostgreSQL (prod)

## 📁 Estrutura do Projeto

```
projeto base de dados/
├── backend/              # Backend Python
│   ├── api/             # Endpoints REST
│   ├── database/        # Modelos e configuração
│   └── config.py        # Configurações
├── frontend/            # Interface web
│   ├── css/            # Estilos
│   ├── js/             # Scripts
│   └── index.html      # Página principal
├── docs/               # Documentação
└── requirements.txt    # Dependências
```

## ⚙️ Instalação

### 1. Clonar/baixar o projeto

### 2. Instalar dependências Python

```bash
pip install -r requirements.txt
```

### 3. Configurar variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e ajuste as configurações:

```bash
cp .env.example .env
```

### 4. Inicializar o banco de dados

```bash
cd backend/database
python init_db.py
```

### 5. Iniciar o servidor (próximo passo)

```bash
cd backend
python app.py
```

### 6. Acessar o sistema

Abrir `frontend/index.html` no navegador ou configurar servidor web.

## 📊 Estrutura do Banco de Dados

### Tabelas Principais

1. **clientes** - Cadastro completo de clientes
2. **excursoes_padrao** - Templates reutilizáveis de excursões
3. **excursoes** - Excursões específicas com datas
4. **participantes_excursao** - Relacionamento clientes ↔ excursões

Para mais detalhes, veja [MODELO_DADOS.md](docs/MODELO_DADOS.md)

## 📖 Documentação

- [Arquitetura do Sistema](docs/ARQUITETURA.md)
- [Modelo de Dados](docs/MODELO_DADOS.md)
- [API REST](docs/API.md)

## 🔄 Próximos Passos

1. ✅ Estrutura de diretórios
2. ✅ Modelos de banco de dados
3. ✅ Frontend básico
4. ✅ Documentação
5. ⏳ API REST (Flask)
6. ⏳ Integração frontend ↔ backend
7. ⏳ Sistema de autenticação
8. ⏳ Relatórios e exports

## 📝 Licença

Projeto proprietário - Lemetur © 2026
