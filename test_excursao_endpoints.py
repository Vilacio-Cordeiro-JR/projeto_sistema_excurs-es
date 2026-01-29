"""
Testar endpoints de excursão
"""
import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from backend.database import SessionLocal
from backend.database.models import Excursao, ParticipanteExcursao

print("=" * 60)
print("TESTE 1: Buscar excursão por ID")
print("=" * 60)

db = SessionLocal()
try:
    excursao = db.query(Excursao).filter(Excursao.id == 1).first()
    
    if not excursao:
        print("❌ Excursão não encontrada")
    else:
        print(f"✅ Excursão encontrada: {excursao.nome}")
        print(f"   Destino: {excursao.destino}")
        print(f"   Preco medio pessoa: {excursao.preco_medio_pessoa}")
        
        # Testar serialização
        try:
            participantes = []
            for p in excursao.participantes:
                participantes.append({
                    'id': p.id,
                    'cliente_id': p.cliente_id,
                    'cliente_nome': p.cliente.nome if p.cliente else '',
                    'valor_total': float(p.valor_total),
                    'valor_pago': float(p.valor_pago),
                    'status_pagamento': p.status_pagamento,
                    'forma_pagamento': p.forma_pagamento,
                    'assento': p.assento,
                    'confirmado': p.confirmado,
                    'observacoes': p.observacoes
                })
            
            resultado = {
                'id': excursao.id,
                'padrao_id': excursao.padrao_id,
                'nome': excursao.nome,
                'destino': excursao.destino,
                'data_inicio': excursao.data_inicio.isoformat() if excursao.data_inicio else None,
                'data_fim': excursao.data_fim.isoformat() if excursao.data_fim else None,
                'vagas_total': excursao.vagas_total,
                'vagas_ocupadas': excursao.vagas_ocupadas,
                'preco_medio_pessoa': float(excursao.preco_medio_pessoa) if excursao.preco_medio_pessoa else None,
                'custos_por_cliente': float(excursao.custos_por_cliente) if excursao.custos_por_cliente else None,
                'custos_abrangentes': float(excursao.custos_abrangentes) if excursao.custos_abrangentes else None,
                'lucro_por_pessoa': float(excursao.lucro_por_pessoa) if excursao.lucro_por_pessoa else None,
                'minimo_pessoas': excursao.minimo_pessoas,
                'status': excursao.status,
                'ponto_encontro': excursao.ponto_encontro,
                'hora_saida': excursao.hora_saida,
                'observacoes': excursao.observacoes,
                'participantes': participantes
            }
            print(f"✅ Serialização OK")
            print(json.dumps(resultado, indent=2, ensure_ascii=False))
        except Exception as e:
            print(f"❌ Erro na serialização: {e}")
            import traceback
            traceback.print_exc()
            
except Exception as e:
    print(f"❌ Erro: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()

print("\n" + "=" * 60)
print("TESTE 2: Deletar participantes")
print("=" * 60)

db = SessionLocal()
try:
    count = db.query(ParticipanteExcursao).filter(ParticipanteExcursao.excursao_id == 1).delete()
    db.commit()
    print(f"✅ {count} participantes deletados")
except Exception as e:
    db.rollback()
    print(f"❌ Erro ao deletar participantes: {e}")
finally:
    db.close()

print("\n" + "=" * 60)
print("TESTE 3: Deletar excursão")
print("=" * 60)

db = SessionLocal()
try:
    excursao = db.query(Excursao).filter(Excursao.id == 1).first()
    if excursao:
        db.delete(excursao)
        db.commit()
        print(f"✅ Excursão deletada")
    else:
        print("⚠️  Excursão já foi deletada ou não existe")
except Exception as e:
    db.rollback()
    print(f"❌ Erro ao deletar: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
