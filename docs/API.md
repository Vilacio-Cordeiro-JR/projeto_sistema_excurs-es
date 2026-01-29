# API REST - Documentação

## Base URL

```
http://localhost:5000/api
```

## Formato de Resposta

Todas as respostas seguem o formato JSON.

### Sucesso
```json
{
  "data": {...},
  "message": "Operação realizada com sucesso"
}
```

### Erro
```json
{
  "error": "Mensagem de erro",
  "details": {...}
}
```

---

## Endpoints - Clientes

### Listar todos os clientes

```http
GET /api/clientes
```

**Query Parameters:**
- `ativo` (optional): filtrar por status (true/false)
- `limit` (optional): limite de resultados
- `offset` (optional): offset para paginação

**Resposta:**
```json
[
  {
    "id": 1,
    "nome": "João Silva",
    "cpf": "123.456.789-00",
    "email": "joao@email.com",
    "telefone": "(11) 98765-4321",
    "cidade": "São Paulo",
    "estado": "SP",
    "ativo": true,
    "data_cadastro": "2026-01-15T10:30:00"
  }
]
```

### Buscar cliente por ID

```http
GET /api/clientes/{id}
```

**Resposta:**
```json
{
  "id": 1,
  "nome": "João Silva",
  "cpf": "123.456.789-00",
  "rg": "12.345.678-9",
  "data_nascimento": "1985-05-20",
  "telefone": "(11) 3333-4444",
  "celular": "(11) 98765-4321",
  "email": "joao@email.com",
  "endereco": "Rua Exemplo, 123",
  "cidade": "São Paulo",
  "estado": "SP",
  "cep": "01234-567",
  "observacoes": "Cliente preferencial",
  "ativo": true,
  "data_cadastro": "2026-01-15T10:30:00",
  "data_atualizacao": "2026-01-20T15:45:00"
}
```

### Criar novo cliente

```http
POST /api/clientes
```

**Body:**
```json
{
  "nome": "Maria Santos",
  "cpf": "987.654.321-00",
  "rg": "98.765.432-1",
  "data_nascimento": "1990-08-15",
  "telefone": "(11) 2222-3333",
  "celular": "(11) 99999-8888",
  "email": "maria@email.com",
  "endereco": "Av. Principal, 456",
  "cidade": "São Paulo",
  "estado": "SP",
  "cep": "01234-999",
  "observacoes": ""
}
```

**Resposta:** (Status 201)
```json
{
  "id": 2,
  "nome": "Maria Santos",
  ...
}
```

### Atualizar cliente

```http
PUT /api/clientes/{id}
```

**Body:** (todos os campos opcionais)
```json
{
  "telefone": "(11) 3333-5555",
  "email": "novoemail@email.com"
}
```

**Resposta:**
```json
{
  "id": 1,
  "nome": "João Silva",
  ...
}
```

### Desativar cliente (soft delete)

```http
DELETE /api/clientes/{id}
```

**Resposta:**
```json
{
  "message": "Cliente desativado com sucesso"
}
```

---

## Endpoints - Padrões de Excursão

### Listar todos os padrões

```http
GET /api/excursoes-padrao
```

**Query Parameters:**
- `ativo` (optional): filtrar por status

**Resposta:**
```json
[
  {
    "id": 1,
    "nome": "Excursão Holambra",
    "descricao": "Viagem para conhecer a cidade das flores",
    "destino": "Holambra, SP",
    "duracao_dias": 2,
    "preco_base": 350.00,
    "inclusos": "Transporte, hospedagem, café da manhã",
    "nao_inclusos": "Almoço, jantar, passeios extras",
    "roteiro": "Dia 1: Saída às 7h...",
    "ativo": true
  }
]
```

### Buscar padrão por ID

```http
GET /api/excursoes-padrao/{id}
```

### Criar novo padrão

```http
POST /api/excursoes-padrao
```

**Body:**
```json
{
  "nome": "Excursão Campos do Jordão",
  "descricao": "Viagem à Suíça Brasileira",
  "destino": "Campos do Jordão, SP",
  "duracao_dias": 3,
  "preco_base": 650.00,
  "inclusos": "Transporte, hospedagem, café da manhã",
  "nao_inclusos": "Almoço, jantar",
  "roteiro": "Dia 1: ...\nDia 2: ...\nDia 3: ..."
}
```

### Atualizar padrão

```http
PUT /api/excursoes-padrao/{id}
```

### Deletar padrão

```http
DELETE /api/excursoes-padrao/{id}
```

---

## Endpoints - Excursões

### Listar todas as excursões

```http
GET /api/excursoes
```

**Query Parameters:**
- `status` (optional): filtrar por status
- `data_inicio_min` (optional): data mínima (YYYY-MM-DD)
- `data_inicio_max` (optional): data máxima (YYYY-MM-DD)

**Resposta:**
```json
[
  {
    "id": 1,
    "padrao_id": 1,
    "nome": "Excursão Holambra - Abril 2026",
    "data_inicio": "2026-04-10",
    "data_fim": "2026-04-12",
    "vagas_total": 50,
    "vagas_ocupadas": 32,
    "preco": 380.00,
    "status": "confirmada",
    "ponto_encontro": "Terminal Rodoviário - Portão 5",
    "hora_saida": "07:00"
  }
]
```

### Buscar excursão por ID

```http
GET /api/excursoes/{id}
```

**Query Parameters:**
- `include_participantes` (optional): incluir lista de participantes

**Resposta:**
```json
{
  "id": 1,
  "padrao_id": 1,
  "padrao": {
    "nome": "Excursão Holambra",
    "destino": "Holambra, SP"
  },
  "nome": "Excursão Holambra - Abril 2026",
  "data_inicio": "2026-04-10",
  "data_fim": "2026-04-12",
  "vagas_total": 50,
  "vagas_ocupadas": 32,
  "vagas_disponiveis": 18,
  "preco": 380.00,
  "status": "confirmada",
  "ponto_encontro": "Terminal Rodoviário - Portão 5",
  "hora_saida": "07:00",
  "participantes": [...]
}
```

### Criar nova excursão

```http
POST /api/excursoes
```

**Body:**
```json
{
  "padrao_id": 1,
  "nome": "Excursão Holambra - Maio 2026",
  "data_inicio": "2026-05-15",
  "data_fim": "2026-05-17",
  "vagas_total": 45,
  "preco": 400.00,
  "ponto_encontro": "Terminal Rodoviário - Portão 5",
  "hora_saida": "07:00",
  "status": "planejada"
}
```

### Atualizar excursão

```http
PUT /api/excursoes/{id}
```

### Deletar excursão

```http
DELETE /api/excursoes/{id}
```

---

## Endpoints - Participantes

### Listar participantes de uma excursão

```http
GET /api/excursoes/{excursao_id}/participantes
```

**Resposta:**
```json
[
  {
    "id": 1,
    "cliente": {
      "id": 1,
      "nome": "João Silva",
      "cpf": "123.456.789-00",
      "telefone": "(11) 98765-4321"
    },
    "valor_total": 380.00,
    "valor_pago": 380.00,
    "status_pagamento": "pago",
    "forma_pagamento": "PIX",
    "assento": "A12",
    "confirmado": true,
    "data_inscricao": "2026-01-20T14:30:00"
  }
]
```

### Adicionar participante à excursão

```http
POST /api/excursoes/{excursao_id}/participantes
```

**Body:**
```json
{
  "cliente_id": 2,
  "valor_total": 380.00,
  "valor_pago": 100.00,
  "status_pagamento": "parcial",
  "forma_pagamento": "Cartão de crédito",
  "assento": "B15",
  "observacoes": "Pagamento em 3x"
}
```

### Atualizar participante

```http
PUT /api/participantes/{id}
```

**Body:**
```json
{
  "valor_pago": 380.00,
  "status_pagamento": "pago",
  "confirmado": true
}
```

### Remover participante

```http
DELETE /api/participantes/{id}
```

---

## Endpoints - Relatórios

### Dashboard - Estatísticas gerais

```http
GET /api/dashboard/stats
```

**Resposta:**
```json
{
  "total_clientes": 150,
  "clientes_ativos": 145,
  "excursoes_ativas": 8,
  "vagas_disponiveis": 127,
  "receita_mes_atual": 45600.00,
  "participantes_mes_atual": 120
}
```

### Relatório de excursões por período

```http
GET /api/relatorios/excursoes
```

**Query Parameters:**
- `data_inicio`: YYYY-MM-DD
- `data_fim`: YYYY-MM-DD

### Relatório financeiro

```http
GET /api/relatorios/financeiro
```

**Query Parameters:**
- `mes`: MM
- `ano`: YYYY

---

## Códigos de Status HTTP

- `200 OK`: Requisição bem-sucedida
- `201 Created`: Recurso criado com sucesso
- `400 Bad Request`: Dados inválidos
- `404 Not Found`: Recurso não encontrado
- `409 Conflict`: Conflito (ex: CPF duplicado)
- `500 Internal Server Error`: Erro no servidor

---

## Autenticação

**Status atual:** Não implementada

**Planejado:**
- JWT (JSON Web Tokens)
- Header: `Authorization: Bearer <token>`
