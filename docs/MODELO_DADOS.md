# Modelo de Dados - Lemetur

## Diagrama de Relacionamento

```
┌─────────────────┐
│    Cliente      │
└────────┬────────┘
         │ 1
         │
         │ N
┌────────▼────────────────┐
│ ParticipanteExcursao   │
└────────┬────────────────┘
         │ N
         │
         │ 1
┌────────▼────────┐        ┌──────────────────┐
│    Excursao     │◄───N───│ ExcursaoPadrao  │
└─────────────────┘   1    └──────────────────┘
```

## Tabelas

### 1. Cliente

Armazena informações completas dos clientes da empresa.

| Campo | Tipo | Descrição | Obrigatório | Único |
|-------|------|-----------|-------------|-------|
| id | Integer | Chave primária | Sim | Sim |
| nome | String(200) | Nome completo | Sim | Não |
| cpf | String(14) | CPF (formato: XXX.XXX.XXX-XX) | Não | Sim |
| rg | String(20) | RG | Não | Não |
| data_nascimento | Date | Data de nascimento | Não | Não |
| telefone | String(20) | Telefone fixo | Não | Não |
| celular | String(20) | Celular | Não | Não |
| email | String(100) | E-mail | Não | Sim |
| endereco | String(300) | Endereço completo | Não | Não |
| cidade | String(100) | Cidade | Não | Não |
| estado | String(2) | UF | Não | Não |
| cep | String(10) | CEP | Não | Não |
| observacoes | Text | Observações gerais | Não | Não |
| ativo | Boolean | Cliente ativo? | Sim | Não |
| data_cadastro | DateTime | Data de cadastro | Sim | Não |
| data_atualizacao | DateTime | Última atualização | Sim | Não |

**Relacionamentos:**
- `participacoes` → ParticipanteExcursao (1:N)

---

### 2. ExcursaoPadrao

Templates/padrões de excursões que servem como base para criar excursões específicas.

| Campo | Tipo | Descrição | Obrigatório | Único |
|-------|------|-----------|-------------|-------|
| id | Integer | Chave primária | Sim | Sim |
| nome | String(200) | Nome do padrão | Sim | Não |
| descricao | Text | Descrição detalhada | Não | Não |
| destino | String(200) | Destino da excursão | Não | Não |
| duracao_dias | Integer | Duração em dias | Não | Não |
| preco_base | Float | Preço base sugerido | Não | Não |
| inclusos | Text | Itens inclusos no pacote | Não | Não |
| nao_inclusos | Text | Itens não inclusos | Não | Não |
| roteiro | Text | Roteiro detalhado | Não | Não |
| observacoes | Text | Observações gerais | Não | Não |
| ativo | Boolean | Padrão ativo? | Sim | Não |
| data_criacao | DateTime | Data de criação | Sim | Não |

**Relacionamentos:**
- `excursoes` → Excursao (1:N)

**Exemplo de uso:**
- Criar padrão "Excursão para Holambra"
- Usar esse padrão para criar múltiplas excursões em datas diferentes

---

### 3. Excursao

Excursões específicas com datas definidas, derivadas de um padrão.

| Campo | Tipo | Descrição | Obrigatório | Único |
|-------|------|-----------|-------------|-------|
| id | Integer | Chave primária | Sim | Sim |
| padrao_id | Integer | FK para ExcursaoPadrao | Sim | Não |
| nome | String(200) | Nome da excursão | Sim | Não |
| data_inicio | Date | Data de início | Sim | Não |
| data_fim | Date | Data de término | Sim | Não |
| vagas_total | Integer | Total de vagas | Sim | Não |
| vagas_ocupadas | Integer | Vagas já ocupadas | Sim | Não |
| preco | Float | Preço da excursão | Sim | Não |
| status | String(20) | Status atual | Sim | Não |
| ponto_encontro | String(300) | Local de encontro | Não | Não |
| hora_saida | String(10) | Horário de saída | Não | Não |
| observacoes | Text | Observações | Não | Não |
| data_criacao | DateTime | Data de criação | Sim | Não |
| data_atualizacao | DateTime | Última atualização | Sim | Não |

**Status possíveis:**
- `planejada`: Em planejamento
- `confirmada`: Confirmada e aberta para inscrições
- `em_andamento`: Excursão em andamento
- `concluida`: Excursão concluída
- `cancelada`: Excursão cancelada

**Relacionamentos:**
- `padrao` → ExcursaoPadrao (N:1)
- `participantes` → ParticipanteExcursao (1:N)

---

### 4. ParticipanteExcursao

Tabela de relacionamento entre clientes e excursões (N:N com atributos).

| Campo | Tipo | Descrição | Obrigatório | Único |
|-------|------|-----------|-------------|-------|
| id | Integer | Chave primária | Sim | Sim |
| cliente_id | Integer | FK para Cliente | Sim | Não |
| excursao_id | Integer | FK para Excursao | Sim | Não |
| valor_pago | Float | Valor já pago | Sim | Não |
| valor_total | Float | Valor total a pagar | Sim | Não |
| status_pagamento | String(20) | Status do pagamento | Sim | Não |
| forma_pagamento | String(50) | Forma de pagamento | Não | Não |
| assento | String(10) | Número do assento | Não | Não |
| observacoes | Text | Observações | Não | Não |
| data_inscricao | DateTime | Data da inscrição | Sim | Não |
| confirmado | Boolean | Inscrição confirmada? | Sim | Não |

**Status de pagamento:**
- `pendente`: Nenhum pagamento realizado
- `parcial`: Pagamento parcial
- `pago`: Pagamento completo

**Relacionamentos:**
- `cliente` → Cliente (N:1)
- `excursao` → Excursao (N:1)

---

## Regras de Negócio

### Cliente
1. CPF e e-mail devem ser únicos (quando informados)
2. Ao menos nome deve ser fornecido
3. Cliente pode ser desativado (soft delete)

### ExcursaoPadrao
1. Serve como template reutilizável
2. Pode ser desativado sem afetar excursões já criadas
3. Alterações não afetam excursões existentes

### Excursao
1. Deve ser derivada de um padrão existente
2. Data de fim deve ser >= data de início
3. Vagas ocupadas não pode exceder vagas totais
4. Status deve seguir o fluxo lógico

### ParticipanteExcursao
1. Cliente não pode se inscrever duas vezes na mesma excursão
2. Valor pago não pode exceder valor total
3. Inscrição só é válida se há vagas disponíveis
4. Ao adicionar participante, incrementar vagas_ocupadas

---

## Índices

Para otimização de consultas:

### Cliente
- `cpf` (único)
- `email` (único)
- `ativo`

### Excursao
- `padrao_id`
- `data_inicio`
- `status`

### ParticipanteExcursao
- `cliente_id`
- `excursao_id`
- Composto: `(cliente_id, excursao_id)` (único)

---

## Queries Comuns

### 1. Listar clientes ativos
```sql
SELECT * FROM clientes WHERE ativo = true ORDER BY nome;
```

### 2. Excursões com vagas disponíveis
```sql
SELECT * FROM excursoes 
WHERE vagas_ocupadas < vagas_total 
AND status IN ('planejada', 'confirmada')
ORDER BY data_inicio;
```

### 3. Participantes de uma excursão
```sql
SELECT c.*, p.valor_pago, p.valor_total, p.status_pagamento
FROM clientes c
JOIN participantes_excursao p ON c.id = p.cliente_id
WHERE p.excursao_id = ?;
```

### 4. Histórico de excursões de um cliente
```sql
SELECT e.*, p.valor_total, p.status_pagamento
FROM excursoes e
JOIN participantes_excursao p ON e.id = p.excursao_id
WHERE p.cliente_id = ?
ORDER BY e.data_inicio DESC;
```
