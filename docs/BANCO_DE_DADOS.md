# 📊 Estrutura do Banco de Dados - Lemetur

## Visão Geral

Banco de dados robusto para gerenciamento de excursões, incluindo:
- ✅ Validações e constraints SQL
- ✅ Índices otimizados para performance
- ✅ Relacionamentos em cascata
- ✅ Auditoria completa (datas de criação/atualização)
- ✅ Tipos de dados precisos (Numeric para valores monetários)

---

## 📋 Tabelas

### 1. **clientes**
Armazena informações dos clientes.

**Colunas:**
- `id` (PK) - Identificador único
- `nome` - Nome completo (obrigatório, indexado)
- `cpf` - CPF único (indexado)
- `rg` - Registro Geral
- `data_nascimento` - Data de nascimento
- `telefone` / `celular` - Contatos
- `email` - Email único (indexado)
- `endereco` - Endereço completo
- `cidade` / `estado` / `cep` - Localização
- `observacoes` - Notas adicionais
- `ativo` - Status ativo/inativo (default: true)
- `data_cadastro` / `data_atualizacao` - Auditoria

**Índices:**
- `idx_cliente_nome_ativo` - Busca por nome + status
- `idx_cliente_cidade_estado` - Busca por localização

**Relacionamentos:**
- 1:N com `participantes_excursao`

---

### 2. **excursoes_padrao**
Templates/modelos para excursões recorrentes.

**Colunas:**
- `id` (PK) - Identificador único
- `nome` - Nome do modelo (indexado)
- `descricao` - Descrição detalhada
- `destino` - Local de destino (obrigatório)
- `duracao_dias` - Duração em dias
- `preco_base` - Preço base sugerido
- `inclusos` - Itens inclusos no pacote
- `nao_inclusos` - Itens não inclusos
- `roteiro` - Roteiro detalhado
- `observacoes` - Notas adicionais
- `ativo` - Status do modelo
- `data_criacao` / `data_atualizacao` - Auditoria

**Constraints:**
- `duracao_dias > 0`
- `preco_base >= 0`

**Relacionamentos:**
- 1:N com `excursoes`

---

### 3. **excursoes**
Excursões específicas com datas definidas.

**Colunas:**
- `id` (PK) - Identificador único
- `padrao_id` (FK) - Referência ao modelo (opcional)
- `nome` - Nome da excursão (indexado)
- `destino` - Local de destino
- `data_inicio` / `data_fim` - Período (indexado)
- `vagas_total` / `vagas_ocupadas` - Controle de vagas
- `preco_medio_pessoa` - Preço médio por pessoa

**Detalhamento Financeiro:**
- `custos_por_cliente` - Custos individuais
- `custos_abrangentes` - Custos fixos
- `lucro_por_pessoa` - Margem de lucro
- `minimo_pessoas` - Mínimo para confirmação

**Logística:**
- `status` - planejada, confirmada, em_andamento, concluida, cancelada
- `ponto_encontro` - Local de partida
- `hora_saida` - Horário de saída
- `observacoes` - Notas adicionais

**Auditoria:**
- `data_criacao` / `data_atualizacao`
- `criado_por` - Usuário responsável

**Constraints:**
- `vagas_total > 0`
- `vagas_ocupadas >= 0`
- `vagas_ocupadas <= vagas_total`
- `data_fim >= data_inicio`
- `preco_medio_pessoa >= 0`
- `minimo_pessoas > 0`

**Índices:**
- `idx_excursao_status_data` - Busca por status e data
- `idx_excursao_destino` - Busca por destino

**Relacionamentos:**
- N:1 com `excursoes_padrao`
- 1:N com `participantes_excursao`
- 1:N com `custos_excursao`
- 1:N com `pagamentos`

---

### 4. **participantes_excursao**
Relacionamento N:N entre clientes e excursões.

**Colunas:**
- `id` (PK) - Identificador único
- `cliente_id` (FK) - Referência ao cliente
- `excursao_id` (FK) - Referência à excursão

**Financeiro:**
- `valor_total` - Valor total da inscrição
- `valor_pago` - Valor já pago
- `status_pagamento` - pendente, parcial, pago
- `forma_pagamento` - Método de pagamento

**Logística:**
- `assento` - Número do assento
- `confirmado` - Status de confirmação
- `observacoes` - Notas adicionais

**Auditoria:**
- `data_inscricao` / `data_atualizacao`

**Constraints:**
- Unique: `cliente_id` + `excursao_id` (cliente não pode se inscrever duas vezes)
- `valor_total >= 0`
- `valor_pago >= 0`
- `valor_pago <= valor_total`

**Índices:**
- `idx_participante_status` - Busca por status de pagamento
- `idx_participante_excursao` - Busca por excursão e confirmação

**Relacionamentos:**
- N:1 com `clientes`
- N:1 com `excursoes`
- 1:N com `pagamentos`

---

### 5. **custos_excursao** ⭐ NOVA
Registro detalhado de custos de cada excursão.

**Colunas:**
- `id` (PK) - Identificador único
- `excursao_id` (FK) - Referência à excursão
- `descricao` - Descrição do custo
- `tipo` - por_cliente ou abrangente
- `valor` - Valor do custo
- `categoria` - hospedagem, transporte, alimentacao, ingresso, guia, seguro, etc
- `data_registro` - Data do registro

**Constraints:**
- `tipo IN ('por_cliente', 'abrangente')`
- `valor >= 0`

**Índices:**
- `idx_custo_excursao_tipo` - Busca por excursão e tipo

**Relacionamentos:**
- N:1 com `excursoes`

---

### 6. **pagamentos** ⭐ NOVA
Registro de todos os pagamentos recebidos.

**Colunas:**
- `id` (PK) - Identificador único
- `participante_id` (FK) - Referência ao participante
- `excursao_id` (FK) - Referência à excursão
- `valor` - Valor do pagamento
- `data_pagamento` - Data/hora do pagamento (indexado)
- `forma_pagamento` - dinheiro, pix, cartao_credito, cartao_debito, transferencia
- `comprovante` - Referência ao comprovante
- `observacoes` - Notas adicionais
- `data_registro` - Data do registro no sistema

**Constraints:**
- `valor > 0`

**Índices:**
- `idx_pagamento_data` - Busca por data
- `idx_pagamento_participante` - Busca por participante

**Relacionamentos:**
- N:1 com `participantes_excursao`
- N:1 com `excursoes`

---

## 🔄 Diagrama de Relacionamentos

```
clientes (1) ←→ (N) participantes_excursao (N) ←→ (1) excursoes
                           ↓
                        (1:N)
                           ↓
                      pagamentos

excursoes_padrao (1) ←→ (N) excursoes
                                ↓
                             (1:N)
                                ↓
                          custos_excursao
```

---

## 🚀 Melhorias Implementadas

### Performance
- ✅ Índices compostos para queries complexas
- ✅ Índices em colunas de busca frequente
- ✅ Foreign keys com índices automáticos

### Integridade
- ✅ Check constraints para validações
- ✅ Unique constraints para evitar duplicações
- ✅ Cascade deletes para manter consistência
- ✅ NOT NULL em campos obrigatórios

### Financeiro
- ✅ Numeric(10,2) para valores monetários (evita problemas de Float)
- ✅ Tabela separada de pagamentos com histórico completo
- ✅ Tabela de custos detalhados por categoria
- ✅ Validações de valores positivos

### Auditoria
- ✅ Timestamps de criação e atualização
- ✅ Campo criado_por para rastreabilidade
- ✅ Histórico completo de pagamentos

---

## 📦 Como Migrar

1. **Backup do banco atual** (se houver dados importantes):
```bash
cp lemetur.db lemetur_backup.db
```

2. **Executar migração**:
```bash
cd backend/database
python migrate.py
```

3. **Escolher se deseja dados de exemplo**:
- Digite 's' para inserir dados de exemplo
- Digite 'n' para começar com banco vazio

---

## 🎯 Próximos Passos

- [ ] Implementar endpoints da API para novas tabelas
- [ ] Criar interface para gerenciar custos
- [ ] Criar interface para registro de pagamentos
- [ ] Relatórios financeiros detalhados
- [ ] Dashboard com gráficos de receitas/despesas
