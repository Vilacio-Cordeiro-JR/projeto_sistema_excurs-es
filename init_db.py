"""
Script para inicializar o banco de dados
"""
from database import engine, Base
from models import Cliente, ExcursaoPadrao, Excursao, ParticipanteExcursao

def init_database():
    """Cria todas as tabelas no banco de dados"""
    print("Criando tabelas no banco de dados...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tabelas criadas com sucesso!")
    print("\nTabelas criadas:")
    print("  - clientes")
    print("  - excursoes_padrao")
    print("  - excursoes")
    print("  - participantes_excursao")

if __name__ == "__main__":
    init_database()
