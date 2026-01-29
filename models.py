"""
Modelos do banco de dados para Clientes e Excursões
"""
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Boolean, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Cliente(Base):
    """Modelo para tabela de Clientes"""
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(200), nullable=False)
    cpf = Column(String(14), unique=True, index=True)
    rg = Column(String(20))
    data_nascimento = Column(Date)
    telefone = Column(String(20))
    celular = Column(String(20))
    email = Column(String(100), unique=True, index=True)
    endereco = Column(String(300))
    cidade = Column(String(100))
    estado = Column(String(2))
    cep = Column(String(10))
    observacoes = Column(Text)
    ativo = Column(Boolean, default=True)
    data_cadastro = Column(DateTime, default=datetime.now)
    data_atualizacao = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relacionamento com excursões
    participacoes = relationship("ParticipanteExcursao", back_populates="cliente")
    
    def __repr__(self):
        return f"<Cliente(id={self.id}, nome='{self.nome}', cpf='{self.cpf}')>"


class ExcursaoPadrao(Base):
    """Modelo padrão para Excursões - template base"""
    __tablename__ = "excursoes_padrao"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(200), nullable=False)
    descricao = Column(Text)
    destino = Column(String(200))
    duracao_dias = Column(Integer)
    preco_base = Column(Float)
    inclusos = Column(Text)  # Itens inclusos no pacote
    nao_inclusos = Column(Text)  # Itens não inclusos
    roteiro = Column(Text)  # Roteiro detalhado
    observacoes = Column(Text)
    ativo = Column(Boolean, default=True)
    data_criacao = Column(DateTime, default=datetime.now)
    
    # Relacionamento com excursões específicas
    excursoes = relationship("Excursao", back_populates="padrao")
    
    def __repr__(self):
        return f"<ExcursaoPadrao(id={self.id}, nome='{self.nome}')>"


class Excursao(Base):
    """Modelo para Excursões específicas (instâncias do padrão)"""
    __tablename__ = "excursoes"
    
    id = Column(Integer, primary_key=True, index=True)
    padrao_id = Column(Integer, ForeignKey("excursoes_padrao.id"), nullable=False)
    nome = Column(String(200), nullable=False)
    data_inicio = Column(Date, nullable=False)
    data_fim = Column(Date, nullable=False)
    vagas_total = Column(Integer, default=50)
    vagas_ocupadas = Column(Integer, default=0)
    preco = Column(Float, nullable=False)
    status = Column(String(20), default="planejada")  # planejada, confirmada, em_andamento, concluida, cancelada
    ponto_encontro = Column(String(300))
    hora_saida = Column(String(10))
    observacoes = Column(Text)
    data_criacao = Column(DateTime, default=datetime.now)
    data_atualizacao = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relacionamentos
    padrao = relationship("ExcursaoPadrao", back_populates="excursoes")
    participantes = relationship("ParticipanteExcursao", back_populates="excursao")
    
    def __repr__(self):
        return f"<Excursao(id={self.id}, nome='{self.nome}', data_inicio='{self.data_inicio}')>"


class ParticipanteExcursao(Base):
    """Tabela de relacionamento entre Clientes e Excursões"""
    __tablename__ = "participantes_excursao"
    
    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    excursao_id = Column(Integer, ForeignKey("excursoes.id"), nullable=False)
    valor_pago = Column(Float, default=0.0)
    valor_total = Column(Float, nullable=False)
    status_pagamento = Column(String(20), default="pendente")  # pendente, parcial, pago
    forma_pagamento = Column(String(50))
    assento = Column(String(10))  # Número do assento no ônibus
    observacoes = Column(Text)
    data_inscricao = Column(DateTime, default=datetime.now)
    confirmado = Column(Boolean, default=False)
    
    # Relacionamentos
    cliente = relationship("Cliente", back_populates="participacoes")
    excursao = relationship("Excursao", back_populates="participantes")
    
    def __repr__(self):
        return f"<ParticipanteExcursao(cliente_id={self.cliente_id}, excursao_id={self.excursao_id})>"
