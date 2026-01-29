"""Script para adicionar excursão de exemplo"""
import sys
import os
from datetime import datetime, date

sys.path.insert(0, os.path.dirname(__file__))

from database import SessionLocal
from database.models import ExcursaoPadrao, Excursao

db = SessionLocal()

try:
    print("📝 Criando excursão de exemplo...")
    
    # Criar padrão
    padrao = ExcursaoPadrao(
        nome="Holambra - Expoflora",
        destino="Holambra, SP",
        descricao="Visita à Expoflora, a maior exposição de flores da América Latina",
        duracao_dias=3,
        preco_base=520.00,
        ativo=True
    )
    db.add(padrao)
    db.flush()
    
    # Criar excursão
    excursao = Excursao(
        padrao_id=padrao.id,
        nome="Holambra - Abril 2026",
        destino="Holambra, SP",
        data_inicio=date(2026, 4, 15),
        data_fim=date(2026, 4, 17),
        vagas_total=45,
        vagas_ocupadas=3,
        preco_medio_pessoa=520.00,
        custos_por_cliente=320.00,
        custos_abrangentes=4500.00,
        lucro_por_pessoa=50.00,
        minimo_pessoas=20,
        status='planejada'
    )
    db.add(excursao)
    db.commit()
    
    print(f"✅ Excursão criada: {excursao.nome}")
    print(f"   ID: {excursao.id}")
    print(f"   Destino: {excursao.destino}")
    print(f"   Período: {excursao.data_inicio} a {excursao.data_fim}")
    print(f"   Preço: R$ {excursao.preco_medio_pessoa}")
    
except Exception as e:
    db.rollback()
    print(f"❌ Erro: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
