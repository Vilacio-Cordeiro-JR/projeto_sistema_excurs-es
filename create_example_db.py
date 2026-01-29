"""
Script para criar banco de dados de exemplo sem dados pessoais
"""
import sqlite3
import os
from datetime import datetime, date

def criar_banco_exemplo():
    """Criar banco de dados de exemplo com dados fictícios"""
    
    # Remover banco de exemplo se existir
    if os.path.exists('lemetur.example.db'):
        os.remove('lemetur.example.db')
    
    print("Criando banco de dados de exemplo...")
    
    # Criar conexão com banco de exemplo
    conn = sqlite3.connect('lemetur.example.db')
    cursor = conn.cursor()
    
    try:
        # Criar tabela de clientes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome VARCHAR(200) NOT NULL,
                cpf VARCHAR(14),
                rg VARCHAR(20),
                data_nascimento DATE,
                telefone VARCHAR(20),
                celular VARCHAR(20),
                email VARCHAR(100),
                endereco VARCHAR(300),
                cidade VARCHAR(100),
                estado VARCHAR(2),
                cep VARCHAR(10),
                observacoes TEXT,
                ativo BOOLEAN DEFAULT 1,
                data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP,
                data_atualizacao DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Criar tabela de padrões de excursão
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS excursoes_padrao (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome VARCHAR(200) NOT NULL,
                descricao TEXT,
                destino VARCHAR(200) NOT NULL,
                duracao_dias INTEGER,
                preco_base DECIMAL(10, 2),
                inclusos TEXT,
                nao_inclusos TEXT,
                roteiro TEXT,
                observacoes TEXT,
                ativo BOOLEAN DEFAULT 1,
                data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Criar tabela de excursões
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS excursoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                padrao_id INTEGER,
                nome VARCHAR(200) NOT NULL,
                destino VARCHAR(200) NOT NULL,
                data_inicio DATE NOT NULL,
                data_fim DATE NOT NULL,
                vagas_total INTEGER DEFAULT 50,
                vagas_ocupadas INTEGER DEFAULT 0,
                preco DECIMAL(10, 2) NOT NULL,
                preco_medio_pessoa DECIMAL(10, 2) NOT NULL,
                custos_por_cliente DECIMAL(10, 2) DEFAULT 0,
                custos_abrangentes DECIMAL(10, 2) DEFAULT 0,
                lucro_por_pessoa DECIMAL(10, 2) DEFAULT 0,
                minimo_pessoas INTEGER DEFAULT 20,
                status VARCHAR(20) DEFAULT 'planejada',
                ponto_encontro VARCHAR(300),
                hora_saida VARCHAR(10),
                observacoes TEXT,
                FOREIGN KEY (padrao_id) REFERENCES excursoes_padrao(id)
            )
        ''')
        
        # Inserir clientes de exemplo
        clientes = [
            ("João Silva", "000.000.000-00", "exemplo1@email.com", "(00) 90000-0000", "São Paulo", "SP", "00000-000"),
            ("Maria Santos", "111.111.111-11", "exemplo2@email.com", "(00) 91111-1111", "Rio de Janeiro", "RJ", "11111-111"),
            ("Pedro Oliveira", "222.222.222-22", "exemplo3@email.com", "(00) 92222-2222", "Belo Horizonte", "MG", "22222-222"),
        ]
        
        for nome, cpf, email, celular, cidade, estado, cep in clientes:
            cursor.execute('''
                INSERT INTO clientes (nome, cpf, email, celular, cidade, estado, cep, ativo)
                VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            ''', (nome, cpf, email, celular, cidade, estado, cep))
        
        # Inserir padrões de excursão
        padroes = [
            ("Holambra - Expoflora", "Excursão para a famosa festa das flores", "Holambra, SP", 2, 500.00, "Transporte, hospedagem, café da manhã", "Almoço, jantar, ingressos"),
            ("Campos do Jordão", "Fim de semana na Suíça Brasileira", "Campos do Jordão, SP", 3, 800.00, "Transporte, hospedagem, café da manhã", "Almoço, jantar"),
        ]
        
        for nome, desc, destino, duracao, preco, inclusos, nao_inclusos in padroes:
            cursor.execute('''
                INSERT INTO excursoes_padrao (nome, descricao, destino, duracao_dias, preco_base, inclusos, nao_inclusos, ativo)
                VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            ''', (nome, desc, destino, duracao, preco, inclusos, nao_inclusos))
        
        # Inserir excursão de exemplo
        cursor.execute('''
            INSERT INTO excursoes (padrao_id, nome, destino, data_inicio, data_fim, vagas_total, 
                                  preco, preco_medio_pessoa, custos_por_cliente, custos_abrangentes, 
                                  lucro_por_pessoa, minimo_pessoas, status)
            VALUES (1, 'Holambra - Expoflora 2026', 'Holambra, SP', '2026-09-15', '2026-09-17', 
                   50, 550.00, 550.00, 300.00, 5000.00, 50.00, 30, 'planejada')
        ''')
        
        conn.commit()
        
        print("✓ Banco de dados de exemplo criado com sucesso!")
        print(f"  - 3 clientes fictícios")
        print(f"  - 2 padrões de excursão")
        print("  - 1 excursão de exemplo")
        print("\n✓ Arquivo: lemetur.example.db")
        print("\nNOTA: Este banco contém apenas dados fictícios para demonstração.")
        print("      Os dados reais estão em lemetur.db (ignorado pelo Git)")
        
    except Exception as e:
        print(f"Erro ao criar banco de exemplo: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == '__main__':
    criar_banco_exemplo()
