"""
Script para adicionar colunas faltantes na tabela excursoes
"""
import sqlite3
import sys
import os

# Conectar ao banco
conn = sqlite3.connect('lemetur.db')
cursor = conn.cursor()

print("🔄 Adicionando colunas faltantes na tabela excursoes...")

try:
    # Adicionar coluna destino
    try:
        cursor.execute('ALTER TABLE excursoes ADD COLUMN destino VARCHAR(200) DEFAULT ""')
        print("✅ Coluna 'destino' adicionada")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("⚠️  Coluna 'destino' já existe")
        else:
            raise
    
    # Renomear coluna preco para preco_medio_pessoa e mudar tipo
    # SQLite não suporta ALTER COLUMN, então precisamos:
    # 1. Criar nova coluna
    # 2. Copiar dados
    # 3. Deletar coluna antiga (não suportado no SQLite)
    # Solução: criar com nome diferente e usar em queries
    
    try:
        cursor.execute('ALTER TABLE excursoes ADD COLUMN preco_medio_pessoa NUMERIC(10,2)')
        cursor.execute('UPDATE excursoes SET preco_medio_pessoa = preco WHERE preco_medio_pessoa IS NULL')
        print("✅ Coluna 'preco_medio_pessoa' adicionada e dados copiados")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("⚠️  Coluna 'preco_medio_pessoa' já existe")
        else:
            raise
    
    # Adicionar colunas financeiras
    try:
        cursor.execute('ALTER TABLE excursoes ADD COLUMN custos_por_cliente NUMERIC(10,2) DEFAULT 0')
        print("✅ Coluna 'custos_por_cliente' adicionada")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("⚠️  Coluna 'custos_por_cliente' já existe")
        else:
            raise
    
    try:
        cursor.execute('ALTER TABLE excursoes ADD COLUMN custos_abrangentes NUMERIC(10,2) DEFAULT 0')
        print("✅ Coluna 'custos_abrangentes' adicionada")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("⚠️  Coluna 'custos_abrangentes' já existe")
        else:
            raise
    
    try:
        cursor.execute('ALTER TABLE excursoes ADD COLUMN lucro_por_pessoa NUMERIC(10,2) DEFAULT 0')
        print("✅ Coluna 'lucro_por_pessoa' adicionada")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("⚠️  Coluna 'lucro_por_pessoa' já existe")
        else:
            raise
    
    try:
        cursor.execute('ALTER TABLE excursoes ADD COLUMN minimo_pessoas INTEGER DEFAULT 20')
        print("✅ Coluna 'minimo_pessoas' adicionada")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("⚠️  Coluna 'minimo_pessoas' já existe")
        else:
            raise
    
    try:
        cursor.execute('ALTER TABLE excursoes ADD COLUMN criado_por VARCHAR(100)')
        print("✅ Coluna 'criado_por' adicionada")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("⚠️  Coluna 'criado_por' já existe")
        else:
            raise
    
    # Commit das mudanças
    conn.commit()
    print("\n✅ Migração concluída com sucesso!")
    
    # Mostrar estrutura atualizada
    cursor.execute('PRAGMA table_info(excursoes)')
    print("\n📋 Estrutura atualizada da tabela:")
    for row in cursor.fetchall():
        print(f"  {row[1]}: {row[2]}")
    
except Exception as e:
    conn.rollback()
    print(f"\n❌ Erro durante migração: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
finally:
    conn.close()
