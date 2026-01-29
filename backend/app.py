"""
Aplicação Flask - API REST
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import sys
import os

# Adicionar o diretório raiz ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import Base, engine, SessionLocal, get_db
from database.models import Cliente, ExcursaoPadrao, Excursao, ParticipanteExcursao
from config import Config

# Criar todas as tabelas
Base.metadata.create_all(bind=engine)

# Inicializar Flask
app = Flask(__name__)
app.config.from_object(Config)

# Habilitar CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})


# ============== ROTAS - CLIENTES ==============

@app.route('/api/clientes', methods=['GET'])
def listar_clientes():
    """Listar todos os clientes"""
    db = SessionLocal()
    try:
        ativo = request.args.get('ativo')
        
        query = db.query(Cliente)
        
        if ativo is not None:
            ativo_bool = ativo.lower() == 'true'
            query = query.filter(Cliente.ativo == ativo_bool)
        
        clientes = query.order_by(Cliente.nome).all()
        
        return jsonify([{
            'id': c.id,
            'nome': c.nome,
            'cpf': c.cpf,
            'rg': c.rg,
            'data_nascimento': c.data_nascimento.isoformat() if c.data_nascimento else None,
            'telefone': c.telefone,
            'celular': c.celular,
            'email': c.email,
            'endereco': c.endereco,
            'cidade': c.cidade,
            'estado': c.estado,
            'cep': c.cep,
            'observacoes': c.observacoes,
            'ativo': c.ativo,
            'data_cadastro': c.data_cadastro.isoformat() if c.data_cadastro else None
        } for c in clientes])
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/clientes/<int:id>', methods=['GET'])
def buscar_cliente(id):
    """Buscar cliente por ID"""
    db = SessionLocal()
    try:
        cliente = db.query(Cliente).filter(Cliente.id == id).first()
        
        if not cliente:
            return jsonify({'error': 'Cliente não encontrado'}), 404
        
        return jsonify({
            'id': cliente.id,
            'nome': cliente.nome,
            'cpf': cliente.cpf,
            'rg': cliente.rg,
            'data_nascimento': cliente.data_nascimento.isoformat() if cliente.data_nascimento else None,
            'telefone': cliente.telefone,
            'celular': cliente.celular,
            'email': cliente.email,
            'endereco': cliente.endereco,
            'cidade': cliente.cidade,
            'estado': cliente.estado,
            'cep': cliente.cep,
            'observacoes': cliente.observacoes,
            'ativo': cliente.ativo,
            'data_cadastro': cliente.data_cadastro.isoformat() if cliente.data_cadastro else None,
            'data_atualizacao': cliente.data_atualizacao.isoformat() if cliente.data_atualizacao else None
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/clientes', methods=['POST'])
def criar_cliente():
    """Criar novo cliente"""
    db = SessionLocal()
    try:
        dados = request.json
        
        # Validar campo obrigatório
        if not dados.get('nome'):
            return jsonify({'error': 'Nome é obrigatório'}), 400
        
        # Converter data de nascimento se fornecida
        data_nascimento = None
        if dados.get('data_nascimento'):
            try:
                data_nascimento = datetime.fromisoformat(dados['data_nascimento'].replace('Z', '+00:00')).date()
            except:
                data_nascimento = datetime.strptime(dados['data_nascimento'], '%Y-%m-%d').date()
        
        # Criar cliente
        cliente = Cliente(
            nome=dados['nome'],
            cpf=dados.get('cpf'),
            rg=dados.get('rg'),
            data_nascimento=data_nascimento,
            telefone=dados.get('telefone'),
            celular=dados.get('celular'),
            email=dados.get('email'),
            endereco=dados.get('endereco'),
            cidade=dados.get('cidade'),
            estado=dados.get('estado'),
            cep=dados.get('cep'),
            observacoes=dados.get('observacoes'),
            ativo=True
        )
        
        db.add(cliente)
        db.commit()
        db.refresh(cliente)
        
        return jsonify({
            'id': cliente.id,
            'nome': cliente.nome,
            'cpf': cliente.cpf,
            'message': 'Cliente criado com sucesso'
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/clientes/<int:id>', methods=['PUT'])
def atualizar_cliente(id):
    """Atualizar cliente"""
    db = SessionLocal()
    try:
        cliente = db.query(Cliente).filter(Cliente.id == id).first()
        
        if not cliente:
            return jsonify({'error': 'Cliente não encontrado'}), 404
        
        dados = request.json
        
        # Atualizar campos
        if 'nome' in dados:
            cliente.nome = dados['nome']
        if 'cpf' in dados:
            cliente.cpf = dados['cpf']
        if 'rg' in dados:
            cliente.rg = dados['rg']
        if 'data_nascimento' in dados:
            try:
                cliente.data_nascimento = datetime.strptime(dados['data_nascimento'], '%Y-%m-%d').date()
            except:
                pass
        if 'telefone' in dados:
            cliente.telefone = dados['telefone']
        if 'celular' in dados:
            cliente.celular = dados['celular']
        if 'email' in dados:
            cliente.email = dados['email']
        if 'endereco' in dados:
            cliente.endereco = dados['endereco']
        if 'cidade' in dados:
            cliente.cidade = dados['cidade']
        if 'estado' in dados:
            cliente.estado = dados['estado']
        if 'cep' in dados:
            cliente.cep = dados['cep']
        if 'observacoes' in dados:
            cliente.observacoes = dados['observacoes']
        
        cliente.data_atualizacao = datetime.now()
        
        db.commit()
        db.refresh(cliente)
        
        return jsonify({
            'id': cliente.id,
            'nome': cliente.nome,
            'message': 'Cliente atualizado com sucesso'
        })
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/clientes/<int:id>', methods=['DELETE'])
def deletar_cliente(id):
    """Desativar cliente (soft delete)"""
    db = SessionLocal()
    try:
        cliente = db.query(Cliente).filter(Cliente.id == id).first()
        
        if not cliente:
            return jsonify({'error': 'Cliente não encontrado'}), 404
        
        cliente.ativo = False
        cliente.data_atualizacao = datetime.now()
        
        db.commit()
        
        return jsonify({'message': 'Cliente desativado com sucesso'})
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


# ============== ROTAS - EXCURSÕES PADRÃO ==============

@app.route('/api/excursoes-padrao', methods=['GET'])
def listar_padroes():
    """Listar todos os padrões de excursões"""
    db = SessionLocal()
    try:
        padroes = db.query(ExcursaoPadrao).filter(ExcursaoPadrao.ativo == True).all()
        
        return jsonify([{
            'id': p.id,
            'nome': p.nome,
            'descricao': p.descricao,
            'destino': p.destino,
            'duracao_dias': p.duracao_dias,
            'preco_base': float(p.preco_base) if p.preco_base else None,
            'inclusos': p.inclusos,
            'nao_inclusos': p.nao_inclusos,
            'roteiro': p.roteiro,
            'ativo': p.ativo
        } for p in padroes])
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


# ============== ROTAS - EXCURSÕES ==============

@app.route('/api/excursoes', methods=['GET'])
def listar_excursoes():
    """Listar todas as excursões"""
    db = SessionLocal()
    try:
        excursoes = db.query(Excursao).all()
        
        resultado = []
        for e in excursoes:
            try:
                excursao_dict = {
                    'id': e.id,
                    'padrao_id': e.padrao_id,
                    'nome': e.nome,
                    'destino': e.destino,
                    'data_inicio': e.data_inicio.isoformat() if e.data_inicio else None,
                    'data_fim': e.data_fim.isoformat() if e.data_fim else None,
                    'vagas_total': e.vagas_total,
                    'vagas_ocupadas': e.vagas_ocupadas,
                    'preco_medio_pessoa': float(e.preco_medio_pessoa) if e.preco_medio_pessoa is not None else 0.0,
                    'custos_por_cliente': float(e.custos_por_cliente) if e.custos_por_cliente is not None else 0.0,
                    'custos_abrangentes': float(e.custos_abrangentes) if e.custos_abrangentes is not None else 0.0,
                    'lucro_por_pessoa': float(e.lucro_por_pessoa) if e.lucro_por_pessoa is not None else 0.0,
                    'minimo_pessoas': e.minimo_pessoas,
                    'status': e.status,
                    'ponto_encontro': e.ponto_encontro,
                    'hora_saida': e.hora_saida,
                    'observacoes': e.observacoes
                }
                resultado.append(excursao_dict)
            except Exception as e_item:
                print(f"Erro ao serializar excursão {e.id}: {e_item}")
                continue
        
        return jsonify(resultado)
    except Exception as e:
        print(f"Erro ao listar excursões: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/excursoes', methods=['POST'])
def criar_excursao():
    """Criar nova excursão"""
    db = SessionLocal()
    try:
        dados = request.json
        
        # Validar campos obrigatórios
        if not dados.get('nome'):
            return jsonify({'error': 'Nome é obrigatório'}), 400
        
        if not dados.get('data_inicio') or not dados.get('data_fim'):
            return jsonify({'error': 'Datas de início e término são obrigatórias'}), 400
        
        # Converter datas
        from datetime import datetime
        try:
            data_inicio = datetime.strptime(dados['data_inicio'], '%Y-%m-%d').date()
            data_fim = datetime.strptime(dados['data_fim'], '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'error': 'Formato de data inválido. Use YYYY-MM-DD'}), 400
        
        # Validar que data_fim >= data_inicio
        if data_fim < data_inicio:
            return jsonify({'error': 'Data de término deve ser maior ou igual à data de início'}), 400
        
        # Criar excursão padrão primeiro usando SQL direto (para evitar problemas com colunas faltantes)
        from sqlalchemy import text
        result = db.execute(
            text("INSERT INTO excursoes_padrao (nome, destino, ativo, data_criacao) VALUES (:nome, :destino, :ativo, datetime('now'))"),
            {"nome": dados['nome'], "destino": dados.get('destino', ''), "ativo": 1}
        )
        db.flush()
        padrao_id = result.lastrowid
        
        # Criar excursão
        preco_final = dados.get('preco_final', 0)
        excursao = Excursao(
            padrao_id=padrao_id,
            nome=dados['nome'],
            destino=dados.get('destino', ''),
            data_inicio=data_inicio,
            data_fim=data_fim,
            vagas_total=dados.get('minimo_pessoas', 50),
            vagas_ocupadas=0,
            preco=preco_final,  # Coluna antiga (obrigatória)
            preco_medio_pessoa=preco_final,  # Coluna nova
            custos_por_cliente=dados.get('total_custos_cliente', 0),
            custos_abrangentes=dados.get('total_custos_abrangentes', 0),
            lucro_por_pessoa=dados.get('lucro_por_pessoa', 0),
            minimo_pessoas=dados.get('minimo_pessoas', 20),
            status='planejada'
        )
        
        db.add(excursao)
        db.commit()
        db.refresh(excursao)
        
        return jsonify({
            'id': excursao.id,
            'nome': excursao.nome,
            'destino': excursao.destino,
            'data_inicio': excursao.data_inicio.isoformat(),
            'data_fim': excursao.data_fim.isoformat(),
            'preco_medio_pessoa': float(excursao.preco_medio_pessoa),
            'message': 'Excursão criada com sucesso'
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/excursoes/<int:id>', methods=['GET'])
def buscar_excursao(id):
    """Buscar excursão por ID com participantes"""
    db = SessionLocal()
    try:
        excursao = db.query(Excursao).filter(Excursao.id == id).first()
        
        if not excursao:
            return jsonify({'error': 'Excursão não encontrada'}), 404
        
        # Buscar participantes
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
        
        return jsonify({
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
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/excursoes/<int:id>', methods=['PUT'])
def atualizar_excursao(id):
    """Atualizar excursão"""
    db = SessionLocal()
    try:
        excursao = db.query(Excursao).filter(Excursao.id == id).first()
        
        if not excursao:
            return jsonify({'error': 'Excursão não encontrada'}), 404
        
        dados = request.json
        
        # Atualizar campos
        if 'nome' in dados:
            excursao.nome = dados['nome']
        if 'destino' in dados:
            excursao.destino = dados['destino']
        if 'data_inicio' in dados:
            excursao.data_inicio = datetime.strptime(dados['data_inicio'], '%Y-%m-%d').date()
        if 'data_fim' in dados:
            excursao.data_fim = datetime.strptime(dados['data_fim'], '%Y-%m-%d').date()
        if 'vagas_total' in dados:
            excursao.vagas_total = dados['vagas_total']
        if 'preco_medio_pessoa' in dados:
            excursao.preco_medio_pessoa = dados['preco_medio_pessoa']
            excursao.preco = dados['preco_medio_pessoa']  # Compatibilidade
        if 'custos_por_cliente' in dados:
            excursao.custos_por_cliente = dados['custos_por_cliente']
        if 'custos_abrangentes' in dados:
            excursao.custos_abrangentes = dados['custos_abrangentes']
        if 'lucro_por_pessoa' in dados:
            excursao.lucro_por_pessoa = dados['lucro_por_pessoa']
        if 'minimo_pessoas' in dados:
            excursao.minimo_pessoas = dados['minimo_pessoas']
        if 'status' in dados:
            excursao.status = dados['status']
        if 'ponto_encontro' in dados:
            excursao.ponto_encontro = dados['ponto_encontro']
        if 'hora_saida' in dados:
            excursao.hora_saida = dados['hora_saida']
        if 'observacoes' in dados:
            excursao.observacoes = dados['observacoes']
        
        db.commit()
        db.refresh(excursao)
        
        return jsonify({
            'id': excursao.id,
            'message': 'Excursão atualizada com sucesso'
        })
    except Exception as e:
        db.rollback()
        print(f"Erro ao atualizar excursão: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/excursoes/<int:id>', methods=['DELETE'])
def deletar_excursao(id):
    """Deletar excursão"""
    db = SessionLocal()
    try:
        excursao = db.query(Excursao).filter(Excursao.id == id).first()
        
        if not excursao:
            return jsonify({'error': 'Excursão não encontrada'}), 404
        
        # Deletar participantes associados
        db.query(ParticipanteExcursao).filter(ParticipanteExcursao.excursao_id == id).delete()
        
        # Deletar excursão
        db.delete(excursao)
        db.commit()
        
        return jsonify({'message': 'Excursão deletada com sucesso'})
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/excursoes/<int:excursao_id>/participantes', methods=['POST'])
def adicionar_participante(excursao_id):
    """Adicionar participante à excursão"""
    db = SessionLocal()
    try:
        dados = request.json
        
        # Verificar se excursão existe
        excursao = db.query(Excursao).filter(Excursao.id == excursao_id).first()
        if not excursao:
            return jsonify({'error': 'Excursão não encontrada'}), 404
        
        # Verificar se cliente existe
        cliente = db.query(Cliente).filter(Cliente.id == dados['cliente_id']).first()
        if not cliente:
            return jsonify({'error': 'Cliente não encontrado'}), 404
        
        # Verificar se já está inscrito
        existente = db.query(ParticipanteExcursao).filter(
            ParticipanteExcursao.cliente_id == dados['cliente_id'],
            ParticipanteExcursao.excursao_id == excursao_id
        ).first()
        
        if existente:
            return jsonify({'error': 'Cliente já está inscrito nesta excursão'}), 409
        
        # Verificar vagas
        if excursao.vagas_ocupadas >= excursao.vagas_total:
            return jsonify({'error': 'Não há vagas disponíveis'}), 400
        
        # Criar participante
        participante = ParticipanteExcursao(
            cliente_id=dados['cliente_id'],
            excursao_id=excursao_id,
            valor_total=dados.get('valor_total', excursao.preco),
            valor_pago=dados.get('valor_pago', 0),
            status_pagamento=dados.get('status_pagamento', 'pendente'),
            forma_pagamento=dados.get('forma_pagamento'),
            assento=dados.get('assento'),
            observacoes=dados.get('observacoes'),
            confirmado=dados.get('confirmado', False)
        )
        
        db.add(participante)
        
        # Incrementar vagas ocupadas
        excursao.vagas_ocupadas += 1
        
        db.commit()
        db.refresh(participante)
        
        return jsonify({
            'id': participante.id,
            'cliente_nome': cliente.nome,
            'message': 'Participante adicionado com sucesso'
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/participantes/<int:id>', methods=['PUT'])
def atualizar_participante(id):
    """Atualizar dados do participante"""
    db = SessionLocal()
    try:
        participante = db.query(ParticipanteExcursao).filter(ParticipanteExcursao.id == id).first()
        
        if not participante:
            return jsonify({'error': 'Participante não encontrado'}), 404
        
        dados = request.json
        
        # Atualizar campos
        if 'valor_total' in dados:
            participante.valor_total = dados['valor_total']
        if 'valor_pago' in dados:
            participante.valor_pago = dados['valor_pago']
            # Atualizar status de pagamento automaticamente
            if participante.valor_pago >= participante.valor_total:
                participante.status_pagamento = 'pago'
            elif participante.valor_pago > 0:
                participante.status_pagamento = 'parcial'
            else:
                participante.status_pagamento = 'pendente'
        if 'status_pagamento' in dados:
            participante.status_pagamento = dados['status_pagamento']
        if 'forma_pagamento' in dados:
            participante.forma_pagamento = dados['forma_pagamento']
        if 'assento' in dados:
            participante.assento = dados['assento']
        if 'confirmado' in dados:
            participante.confirmado = dados['confirmado']
        if 'observacoes' in dados:
            participante.observacoes = dados['observacoes']
        
        db.commit()
        db.refresh(participante)
        
        return jsonify({
            'id': participante.id,
            'message': 'Participante atualizado com sucesso'
        })
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


@app.route('/api/participantes/<int:id>', methods=['DELETE'])
def remover_participante(id):
    """Remover participante da excursão"""
    db = SessionLocal()
    try:
        participante = db.query(ParticipanteExcursao).filter(ParticipanteExcursao.id == id).first()
        
        if not participante:
            return jsonify({'error': 'Participante não encontrado'}), 404
        
        # Decrementar vagas ocupadas
        excursao = db.query(Excursao).filter(Excursao.id == participante.excursao_id).first()
        if excursao:
            excursao.vagas_ocupadas = max(0, excursao.vagas_ocupadas - 1)
        
        db.delete(participante)
        db.commit()
        
        return jsonify({'message': 'Participante removido com sucesso'})
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


# ============== ROTA RAIZ ==============

@app.route('/')
def index():
    """Rota raiz"""
    return jsonify({
        'message': 'API Lemetur - Sistema de Gerenciamento de Excursões',
        'version': '1.0.0',
        'endpoints': {
            'clientes': '/api/clientes',
            'excursoes-padrao': '/api/excursoes-padrao',
            'excursoes': '/api/excursoes'
        }
    })


@app.route('/api/dashboard/stats', methods=['GET'])
def dashboard_stats():
    """Estatísticas do dashboard"""
    db = SessionLocal()
    try:
        total_clientes = db.query(Cliente).filter(Cliente.ativo == True).count()
        excursoes_ativas = db.query(Excursao).filter(
            Excursao.status.in_(['planejada', 'confirmada', 'em_andamento'])
        ).count()
        
        # Calcular vagas disponíveis
        excursoes = db.query(Excursao).filter(
            Excursao.status.in_(['planejada', 'confirmada'])
        ).all()
        vagas_disponiveis = sum(e.vagas_total - e.vagas_ocupadas for e in excursoes)
        
        return jsonify({
            'total_clientes': total_clientes,
            'excursoes_ativas': excursoes_ativas,
            'vagas_disponiveis': vagas_disponiveis,
            'receita_mensal': 0.0  # TODO: Implementar cálculo real
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()


if __name__ == '__main__':
    print('🚀 Servidor iniciando...')
    print(f'📍 URL: http://localhost:{Config.API_PORT}')
    print(f'📊 Dashboard: http://localhost:{Config.API_PORT}/api/dashboard/stats')
    print(f'👥 Clientes: http://localhost:{Config.API_PORT}/api/clientes')
    print('\n✅ Servidor rodando! Pressione Ctrl+C para parar.\n')
    
    app.run(
        host=Config.API_HOST,
        port=Config.API_PORT,
        debug=Config.DEBUG
    )
