"""
Testar criação de excursão via código Python
"""
import sys
import os
from datetime import datetime, date

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from database import SessionLocal
from database.models import Excursao
from sqlalchemy import text

print("=" * 60)
print("TESTE: Criar Excursão")
print("=" * 60)

db = SessionLocal()

try:
    dados = {
        'nome': 'Teste Excursão Nova',
        'destino': 'São Paulo, SP',
        'data_inicio': '2026-06-01',
        'data_fim': '2026-06-03',
        'minimo_pessoas': 30,
        'lucro_por_pessoa': 70,
        'total_custos_cliente': 400,
        'total_custos_abrangentes': 6000,
        'preco_final': 700
    }
    
    # Converter datas
    data_inicio = datetime.strptime(dados['data_inicio'], '%Y-%m-%d').date()
    data_fim = datetime.strptime(dados['data_fim'], '%Y-%m-%d').date()
    
    print(f"📝 Dados: {dados['nome']}")
    print(f"   Destino: {dados['destino']}")
    print(f"   Período: {data_inicio} a {data_fim}")
    
    # Criar padrão
    print("\n1. Criando padrão...")
    result = db.execute(
        text("INSERT INTO excursoes_padrao (nome, destino, ativo, data_criacao) VALUES (:nome, :destino, :ativo, datetime('now'))"),
        {"nome": dados['nome'], "destino": dados.get('destino', ''), "ativo": 1}
    )
    db.flush()
    padrao_id = result.lastrowid
    print(f"   ✅ Padrão criado com ID: {padrao_id}")
    
    # Criar excursão
    print("\n2. Criando excursão...")
    preco_final = dados.get('preco_final', 0)
    excursao = Excursao(
        padrao_id=padrao_id,
        nome=dados['nome'],
        destino=dados.get('destino', ''),
        data_inicio=data_inicio,
        data_fim=data_fim,
        vagas_total=dados.get('minimo_pessoas', 50),
        vagas_ocupadas=0,
        preco=preco_final,
        preco_medio_pessoa=preco_final,
        custos_por_cliente=dados.get('total_custos_cliente', 0),
        custos_abrangentes=dados.get('total_custos_abrangentes', 0),
        lucro_por_pessoa=dados.get('lucro_por_pessoa', 0),
        minimo_pessoas=dados.get('minimo_pessoas', 20),
        status='planejada'
    )
    
    db.add(excursao)
    db.commit()
    db.refresh(excursao)
    
    print(f"   ✅ Excursão criada com ID: {excursao.id}")
    
    print("\n" + "=" * 60)
    print("✅ TESTE PASSOU!")
    print("=" * 60)
    
except Exception as e:
    db.rollback()
    print(f"\n❌ ERRO: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
