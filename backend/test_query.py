"""Script de teste para diagnosticar erro"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from database import SessionLocal
from database.models import Excursao

db = SessionLocal()
try:
    print("Buscando excursões...")
    excursoes = db.query(Excursao).all()
    print(f"✅ Total: {len(excursoes)} excursões")
    
    for e in excursoes:
        print(f"\n--- Excursão {e.id} ---")
        print(f"Nome: {e.nome}")
        print(f"Destino: {e.destino}")
        print(f"Data início: {e.data_inicio}")
        print(f"Data fim: {e.data_fim}")
        print(f"Preço médio: {e.preco_medio_pessoa}")
        print(f"Status: {e.status}")
        
        # Tentar serializar como JSON
        try:
            resultado = {
                'id': e.id,
                'padrao_id': e.padrao_id,
                'nome': e.nome,
                'destino': e.destino,
                'data_inicio': e.data_inicio.isoformat() if e.data_inicio else None,
                'data_fim': e.data_fim.isoformat() if e.data_fim else None,
                'vagas_total': e.vagas_total,
                'vagas_ocupadas': e.vagas_ocupadas,
                'preco_medio_pessoa': float(e.preco_medio_pessoa) if e.preco_medio_pessoa else None,
                'custos_por_cliente': float(e.custos_por_cliente) if e.custos_por_cliente else None,
                'custos_abrangentes': float(e.custos_abrangentes) if e.custos_abrangentes else None,
                'lucro_por_pessoa': float(e.lucro_por_pessoa) if e.lucro_por_pessoa else None,
                'minimo_pessoas': e.minimo_pessoas,
                'status': e.status,
                'ponto_encontro': e.ponto_encontro,
                'hora_saida': e.hora_saida,
                'observacoes': e.observacoes
            }
            print(f"✅ Serialização OK: {resultado}")
        except Exception as ex:
            print(f"❌ Erro na serialização: {ex}")
            import traceback
            traceback.print_exc()
            
except Exception as ex:
    print(f"❌ ERRO: {ex}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
