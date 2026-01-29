"""
Modelos do banco de dados para Clientes e Excursões - Versão Robusta
"""
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Boolean, Text, DateTime, Numeric, CheckConstraint, UniqueConstraint, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class Cliente(Base):
    """Modelo para tabela de Clientes"""
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(200), nullable=False, index=True)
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
    ativo = Column(Boolean, default=True, nullable=False)
    data_cadastro = Column(DateTime, default=datetime.now, nullable=False)
    data_atualizacao = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    
    # Relacionamento com excursões
    participacoes = relationship("ParticipanteExcursao", back_populates="cliente", cascade="all, delete-orphan")
    
    # Índices compostos para buscas otimizadas
    __table_args__ = (
        Index('idx_cliente_nome_ativo', 'nome', 'ativo'),
        Index('idx_cliente_cidade_estado', 'cidade', 'estado'),
    )
    
    def __repr__(self):
        return f"<Cliente(id={self.id}, nome='{self.nome}', cpf='{self.cpf}')>"


class ExcursaoPadrao(Base):
    """Modelo padrão para Excursões - template base"""
    __tablename__ = "excursoes_padrao"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(200), nullable=False, index=True)
    descricao = Column(Text)
    destino = Column(String(200), nullable=False)
    duracao_dias = Column(Integer)
    preco_base = Column(Numeric(10, 2))
    inclusos = Column(Text)
    nao_inclusos = Column(Text)
    roteiro = Column(Text)
    observacoes = Column(Text)
    ativo = Column(Boolean, default=True, nullable=False)
    data_criacao = Column(DateTime, default=datetime.now, nullable=False)
    data_atualizacao = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relacionamento com excursões específicas
    excursoes = relationship("Excursao", back_populates="padrao")
    
    __table_args__ = (
        CheckConstraint('duracao_dias > 0', name='check_duracao_positiva'),
        CheckConstraint('preco_base >= 0', name='check_preco_positivo'),
    )
    
    def __repr__(self):
        return f"<ExcursaoPadrao(id={self.id}, nome='{self.nome}')>"


class Excursao(Base):
    """Modelo para Excursões específicas"""
    __tablename__ = "excursoes"
    
    id = Column(Integer, primary_key=True, index=True)
    padrao_id = Column(Integer, ForeignKey("excursoes_padrao.id", ondelete="SET NULL"))
    nome = Column(String(200), nullable=False, index=True)
    destino = Column(String(200), nullable=False)
    data_inicio = Column(Date, nullable=False, index=True)
    data_fim = Column(Date, nullable=False)
    vagas_total = Column(Integer, default=50, nullable=False)
    vagas_ocupadas = Column(Integer, default=0, nullable=False)
    preco = Column(Numeric(10, 2), nullable=False)  # Coluna antiga (compatibilidade)
    preco_medio_pessoa = Column(Numeric(10, 2), nullable=False)
    
    # Detalhamento financeiro
    custos_por_cliente = Column(Numeric(10, 2), default=0)
    custos_abrangentes = Column(Numeric(10, 2), default=0)
    lucro_por_pessoa = Column(Numeric(10, 2), default=0)
    minimo_pessoas = Column(Integer, default=20, nullable=False)
    
    # Status e logística
    status = Column(String(20), default="planejada", nullable=False, index=True)
    ponto_encontro = Column(String(300))
    hora_saida = Column(String(10))
    observacoes = Column(Text)
    
    # Auditoria
    data_criacao = Column(DateTime, default=datetime.now, nullable=False)
    data_atualizacao = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    criado_por = Column(String(100))
    
    # Relacionamentos
    padrao = relationship("ExcursaoPadrao", back_populates="excursoes")
    participantes = relationship("ParticipanteExcursao", back_populates="excursao", cascade="all, delete-orphan")
    custos = relationship("CustoExcursao", back_populates="excursao", cascade="all, delete-orphan")
    pagamentos = relationship("Pagamento", back_populates="excursao", cascade="all, delete-orphan")
    
    __table_args__ = (
        CheckConstraint('vagas_total > 0', name='check_vagas_positivas'),
        CheckConstraint('vagas_ocupadas >= 0', name='check_ocupadas_positivas'),
        CheckConstraint('vagas_ocupadas <= vagas_total', name='check_ocupadas_menor_total'),
        CheckConstraint('data_fim >= data_inicio', name='check_datas_validas'),
        CheckConstraint('preco_medio_pessoa >= 0', name='check_preco_positivo'),
        CheckConstraint('minimo_pessoas > 0', name='check_minimo_positivo'),
        Index('idx_excursao_status_data', 'status', 'data_inicio'),
        Index('idx_excursao_destino', 'destino'),
    )
    
    def __repr__(self):
        return f"<Excursao(id={self.id}, nome='{self.nome}', data_inicio='{self.data_inicio}')>"


class ParticipanteExcursao(Base):
    """Tabela de relacionamento entre Clientes e Excursões"""
    __tablename__ = "participantes_excursao"
    
    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id", ondelete="CASCADE"), nullable=False)
    excursao_id = Column(Integer, ForeignKey("excursoes.id", ondelete="CASCADE"), nullable=False)
    
    # Financeiro
    valor_total = Column(Numeric(10, 2), nullable=False)
    valor_pago = Column(Numeric(10, 2), default=0.0, nullable=False)
    status_pagamento = Column(String(20), default="pendente", nullable=False)
    forma_pagamento = Column(String(50))
    
    # Logística
    assento = Column(String(10))
    confirmado = Column(Boolean, default=False, nullable=False)
    observacoes = Column(Text)
    
    # Auditoria
    data_inscricao = Column(DateTime, default=datetime.now, nullable=False)
    data_atualizacao = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relacionamentos
    cliente = relationship("Cliente", back_populates="participacoes")
    excursao = relationship("Excursao", back_populates="participantes")
    pagamentos = relationship("Pagamento", back_populates="participante", cascade="all, delete-orphan")
    
    __table_args__ = (
        UniqueConstraint('cliente_id', 'excursao_id', name='uq_cliente_excursao'),
        CheckConstraint('valor_total >= 0', name='check_valor_total_positivo'),
        CheckConstraint('valor_pago >= 0', name='check_valor_pago_positivo'),
        CheckConstraint('valor_pago <= valor_total', name='check_pago_menor_total'),
        Index('idx_participante_status', 'status_pagamento'),
        Index('idx_participante_excursao', 'excursao_id', 'confirmado'),
    )
    
    def __repr__(self):
        return f"<ParticipanteExcursao(cliente_id={self.cliente_id}, excursao_id={self.excursao_id})>"


class CustoExcursao(Base):
    """Tabela para armazenar custos detalhados de cada excursão"""
    __tablename__ = "custos_excursao"
    
    id = Column(Integer, primary_key=True, index=True)
    excursao_id = Column(Integer, ForeignKey("excursoes.id", ondelete="CASCADE"), nullable=False)
    descricao = Column(String(200), nullable=False)
    tipo = Column(String(20), nullable=False)  # 'por_cliente' ou 'abrangente'
    valor = Column(Numeric(10, 2), nullable=False)
    categoria = Column(String(50))  # hospedagem, transporte, alimentacao, ingresso, guia, etc
    data_registro = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamento
    excursao = relationship("Excursao", back_populates="custos")
    
    __table_args__ = (
        CheckConstraint("tipo IN ('por_cliente', 'abrangente')", name='check_tipo_custo'),
        CheckConstraint('valor >= 0', name='check_valor_custo_positivo'),
        Index('idx_custo_excursao_tipo', 'excursao_id', 'tipo'),
    )
    
    def __repr__(self):
        return f"<CustoExcursao(id={self.id}, descricao='{self.descricao}', valor={self.valor})>"


class Pagamento(Base):
    """Tabela para registro de pagamentos"""
    __tablename__ = "pagamentos"
    
    id = Column(Integer, primary_key=True, index=True)
    participante_id = Column(Integer, ForeignKey("participantes_excursao.id", ondelete="CASCADE"), nullable=False)
    excursao_id = Column(Integer, ForeignKey("excursoes.id", ondelete="CASCADE"), nullable=False)
    valor = Column(Numeric(10, 2), nullable=False)
    data_pagamento = Column(DateTime, nullable=False, index=True)
    forma_pagamento = Column(String(50), nullable=False)  # dinheiro, pix, cartao_credito, cartao_debito, transferencia
    comprovante = Column(String(500))  # caminho ou referência do comprovante
    observacoes = Column(Text)
    data_registro = Column(DateTime, default=datetime.now, nullable=False)
    
    # Relacionamentos
    participante = relationship("ParticipanteExcursao", back_populates="pagamentos")
    excursao = relationship("Excursao", back_populates="pagamentos")
    
    __table_args__ = (
        CheckConstraint('valor > 0', name='check_valor_pagamento_positivo'),
        Index('idx_pagamento_data', 'data_pagamento'),
        Index('idx_pagamento_participante', 'participante_id'),
    )
    
    def __repr__(self):
        return f"<Pagamento(id={self.id}, valor={self.valor}, data={self.data_pagamento})>"
