"""
Script de migração e inicialização do banco de dados
"""
import sys
import os
from datetime import datetime, date

# Adicionar o diretório backend ao path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from database.database import Base, engine, SessionLocal
from database.models import Cliente, ExcursaoPadrao, Excursao, ParticipanteExcursao, CustoExcursao, Pagamento


def drop_all_tables():
    """Deletar todas as tabelas"""
    print("🗑️  Deletando tabelas antigas...")
    Base.metadata.drop_all(bind=engine)
    print("✅ Tabelas antigas deletadas")


def create_all_tables():
    """Criar todas as tabelas"""
    print("📊 Criando estrutura do banco de dados...")
    Base.metadata.create_all(bind=engine)
    print("✅ Todas as tabelas criadas com sucesso!")
    
    # Listar tabelas criadas
    print("\n📋 Tabelas criadas:")
    for table_name in Base.metadata.tables.keys():
        print(f"   - {table_name}")


def seed_example_data():
    """Inserir dados de exemplo"""
    print("\n🌱 Inserindo dados de exemplo...")
    db = SessionLocal()
    
    try:
        # Verificar se já existem dados
        if db.query(Cliente).count() > 0:
            print("⚠️  Banco já contém dados. Pulando seed.")
            return
        
        # Criar clientes de exemplo
        clientes = [
            Cliente(
                nome="João Silva Santos",
                cpf="123.456.789-00",
                rg="12.345.678-9",
                data_nascimento=date(1985, 5, 15),
                telefone="(11) 3456-7890",
                celular="(11) 98765-4321",
                email="joao.silva@email.com",
                endereco="Rua das Flores, 123, Centro",
                cidade="São Paulo",
                estado="SP",
                cep="01234-567",
                observacoes="Cliente VIP"
            ),
            Cliente(
                nome="Maria Oliveira Costa",
                cpf="987.654.321-00",
                celular="(11) 91234-5678",
                email="maria.oliveira@email.com",
                cidade="Campinas",
                estado="SP"
            ),
            Cliente(
                nome="Pedro Henrique Souza",
                cpf="456.789.123-00",
                celular="(19) 99876-5432",
                email="pedro.souza@email.com",
                cidade="Santos",
                estado="SP"
            )
        ]
        
        for cliente in clientes:
            db.add(cliente)
        
        db.commit()
        print(f"✅ {len(clientes)} clientes criados")
        
        # Criar padrão de excursão
        padrao = ExcursaoPadrao(
            nome="Excursão Holambra - Campos do Jordão",
            descricao="Viagem completa para Holambra e Campos do Jordão",
            destino="Holambra/Campos do Jordão - SP",
            duracao_dias=3,
            preco_base=450.00,
            inclusos="Transporte, hospedagem, café da manhã, guia turístico",
            nao_inclusos="Almoço, jantar, ingressos opcionais",
            roteiro="Dia 1: Saída e chegada em Holambra\nDia 2: Passeio por Campos do Jordão\nDia 3: Retorno",
            observacoes="Levar roupas de frio"
        )
        db.add(padrao)
        db.commit()
        print("✅ Padrão de excursão criado")
        
        # Criar excursão específica
        excursao = Excursao(
            padrao_id=padrao.id,
            nome="Holambra - Abril 2026",
            destino="Holambra/Campos do Jordão - SP",
            data_inicio=date(2026, 4, 15),
            data_fim=date(2026, 4, 17),
            vagas_total=45,
            vagas_ocupadas=3,
            preco_medio_pessoa=520.00,
            custos_por_cliente=320.00,
            custos_abrangentes=4500.00,
            lucro_por_pessoa=50.00,
            minimo_pessoas=30,
            status="confirmada",
            ponto_encontro="Terminal Rodoviário - São Paulo",
            hora_saida="07:00"
        )
        db.add(excursao)
        db.commit()
        print("✅ Excursão criada")
        
        # Adicionar custos detalhados
        custos = [
            CustoExcursao(
                excursao_id=excursao.id,
                descricao="Hospedagem (2 diárias)",
                tipo="por_cliente",
                valor=180.00,
                categoria="hospedagem"
            ),
            CustoExcursao(
                excursao_id=excursao.id,
                descricao="Café da manhã",
                tipo="por_cliente",
                valor=40.00,
                categoria="alimentacao"
            ),
            CustoExcursao(
                excursao_id=excursao.id,
                descricao="Ingresso Expoflora",
                tipo="por_cliente",
                valor=100.00,
                categoria="ingresso"
            ),
            CustoExcursao(
                excursao_id=excursao.id,
                descricao="Aluguel do ônibus",
                tipo="abrangente",
                valor=3500.00,
                categoria="transporte"
            ),
            CustoExcursao(
                excursao_id=excursao.id,
                descricao="Guia turístico",
                tipo="abrangente",
                valor=800.00,
                categoria="guia"
            ),
            CustoExcursao(
                excursao_id=excursao.id,
                descricao="Seguro viagem",
                tipo="abrangente",
                valor=200.00,
                categoria="seguro"
            )
        ]
        
        for custo in custos:
            db.add(custo)
        
        db.commit()
        print(f"✅ {len(custos)} custos registrados")
        
        # Adicionar participantes
        participantes = [
            ParticipanteExcursao(
                cliente_id=clientes[0].id,
                excursao_id=excursao.id,
                valor_total=520.00,
                valor_pago=520.00,
                status_pagamento="pago",
                forma_pagamento="pix",
                assento="A1",
                confirmado=True
            ),
            ParticipanteExcursao(
                cliente_id=clientes[1].id,
                excursao_id=excursao.id,
                valor_total=520.00,
                valor_pago=260.00,
                status_pagamento="parcial",
                forma_pagamento="cartao_credito",
                assento="A2",
                confirmado=True
            ),
            ParticipanteExcursao(
                cliente_id=clientes[2].id,
                excursao_id=excursao.id,
                valor_total=520.00,
                valor_pago=0.00,
                status_pagamento="pendente",
                assento="A3",
                confirmado=False
            )
        ]
        
        for participante in participantes:
            db.add(participante)
        
        db.commit()
        print(f"✅ {len(participantes)} participantes inscritos")
        
        # Adicionar pagamentos
        pagamento1 = Pagamento(
            participante_id=participantes[0].id,
            excursao_id=excursao.id,
            valor=520.00,
            data_pagamento=datetime(2026, 3, 10, 14, 30),
            forma_pagamento="pix",
            observacoes="Pagamento integral via PIX"
        )
        
        pagamento2 = Pagamento(
            participante_id=participantes[1].id,
            excursao_id=excursao.id,
            valor=260.00,
            data_pagamento=datetime(2026, 3, 15, 10, 15),
            forma_pagamento="cartao_credito",
            observacoes="Primeira parcela (50%)"
        )
        
        db.add(pagamento1)
        db.add(pagamento2)
        db.commit()
        print("✅ 2 pagamentos registrados")
        
        print("\n🎉 Dados de exemplo inseridos com sucesso!")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erro ao inserir dados: {e}")
    finally:
        db.close()


def main():
    """Função principal"""
    print("=" * 60)
    print("   MIGRAÇÃO DO BANCO DE DADOS - LEMETUR")
    print("=" * 60)
    
    print("\n⚠️  ATENÇÃO: Este script irá recriar todas as tabelas!")
    resposta = input("Deseja continuar? (s/n): ")
    
    if resposta.lower() != 's':
        print("Operação cancelada.")
        return
    
    # Deletar tabelas antigas
    drop_all_tables()
    
    # Criar novas tabelas
    create_all_tables()
    
    # Perguntar se deseja inserir dados de exemplo
    print("\n" + "=" * 60)
    resposta = input("Deseja inserir dados de exemplo? (s/n): ")
    
    if resposta.lower() == 's':
        seed_example_data()
    
    print("\n" + "=" * 60)
    print("   ✅ MIGRAÇÃO CONCLUÍDA COM SUCESSO!")
    print("=" * 60)


if __name__ == "__main__":
    main()
