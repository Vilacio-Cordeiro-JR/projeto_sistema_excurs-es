"""Inserir excursão via SQL direto"""
import sqlite3

conn = sqlite3.connect('lemetur.db')
cursor = conn.cursor()

# Primeiro inserir um padrão (simplificado - apenas nome e destino)
cursor.execute("""
    INSERT INTO excursoes_padrao (nome, destino, ativo, data_criacao)
    VALUES ('Holambra - Expoflora', 'Holambra, SP', 1, datetime('now'))
""")
padrao_id = cursor.lastrowid
print(f"✅ Padrão criado com ID: {padrao_id}")

# Agora inserir a excursão
cursor.execute("""
    INSERT INTO excursoes (
        padrao_id, nome, destino, data_inicio, data_fim, 
        vagas_total, vagas_ocupadas, preco, preco_medio_pessoa,
        custos_por_cliente, custos_abrangentes, lucro_por_pessoa,
        minimo_pessoas, status
    ) VALUES (
        ?, 'Holambra - Abril 2026', 'Holambra, SP', '2026-04-15', '2026-04-17',
        45, 3, 520.00, 520.00,
        320.00, 4500.00, 50.00,
        20, 'planejada'
    )
""", (padrao_id,))

conn.commit()
print("✅ Excursão criada com sucesso!")

# Verificar
cursor.execute("SELECT id, nome, destino, data_inicio, preco_medio_pessoa FROM excursoes")
for row in cursor.fetchall():
    print(f"   ID: {row[0]}, Nome: {row[1]}, Destino: {row[2]}, Data: {row[3]}, Preço: R$ {row[4]}")

conn.close()
