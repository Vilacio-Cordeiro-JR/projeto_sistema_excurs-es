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
├── INICIAR.bat         # Script de inicialização (Windows)
└── requirements.txt    # Dependências
```

## 🔒 Segurança e Privacidade

**IMPORTANTE**: Este repositório está configurado para proteger dados pessoais:

- ✅ `lemetur.db` (banco real com dados) é **ignorado** pelo Git
- ✅ `lemetur.example.db` contém apenas dados fictícios para demonstração
- ✅ `.env` e arquivos sensíveis são ignorados
- ✅ Use `create_example_db.py` para recriar o banco de exemplo

**Nunca commite dados pessoais reais!**

## ⚙️ Instalação e Execução

### Método Rápido (Windows)

1. Dê duplo clique em `INICIAR.bat`
2. O sistema irá:
   - Verificar Python
   - Criar ambiente virtual automaticamente
   - Instalar dependências
   - Iniciar o backend
   - Abrir o frontend no navegador

### Método Manual

1. **Criar ambiente virtual**
```bash
python -m venv venv
```

2. **Ativar ambiente virtual**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instalar dependências**
```bash
pip install -r requirements.txt
```

4. **Inicializar banco de dados**
```bash
python init_db.py
# OU criar banco de exemplo
python create_example_db.py
```

5. **Iniciar backend**
```bash
cd backend
python app.py
```

6. **Abrir frontend**
Abra o arquivo `frontend/index.html` no navegador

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
