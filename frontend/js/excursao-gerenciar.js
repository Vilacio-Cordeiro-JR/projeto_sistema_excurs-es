/**
 * Gerenciamento de Excursão - Tela de Trabalho
 */

let excursaoAtual = null;

/**
 * Abrir tela de gerenciamento da excursão
 */
async function abrirGerenciamentoExcursao(excursaoId) {
    try {
        // Buscar dados da excursão
        const excursao = await apiRequest(`/excursoes/${excursaoId}`);
        excursaoAtual = excursao;
        
        // Criar modal de gerenciamento
        criarModalGerenciamento(excursao);
        
        // Mostrar modal
        const modal = document.getElementById('modal-gerenciar-excursao');
        modal.classList.add('active');
        
    } catch (error) {
        console.error('Erro ao carregar excursão:', error);
        showError('Erro ao carregar excursão');
    }
}

/**
 * Criar modal de gerenciamento
 */
function criarModalGerenciamento(excursao) {
    // Remover modal anterior se existir
    const oldModal = document.getElementById('modal-gerenciar-excursao');
    if (oldModal) {
        oldModal.remove();
    }
    
    const modal = document.createElement('div');
    modal.id = 'modal-gerenciar-excursao';
    modal.className = 'modal active';
    
    modal.innerHTML = `
        <div class="modal-content modal-large">
            <div class="modal-header">
                <h2>${excursao.nome}</h2>
                <span class="close" onclick="fecharGerenciamentoExcursao()">&times;</span>
            </div>
            <div class="gerenciamento-content">
                <!-- Informações da Excursão -->
                <div class="info-section">
                    <div class="info-grid">
                        <div class="info-item">
                            <span class="info-label">Vagas Totais:</span>
                            <span class="info-value">${excursao.vagas_total}</span>
                        </div>
                        <div class="info-item">
                            <span class="info-label">Vagas Ocupadas:</span>
                            <span class="info-value">${excursao.vagas_ocupadas}</span>
                        </div>
                        <div class="info-item">
                            <span class="info-label">Vagas Disponíveis:</span>
                            <span class="info-value">${excursao.vagas_total - excursao.vagas_ocupadas}</span>
                        </div>
                        <div class="info-item">
                            <span class="info-label">Preço Base:</span>
                            <span class="info-value">${formatCurrency(excursao.preco_medio_pessoa)}</span>
                        </div>
                    </div>
                </div>
                
                <!-- Ações -->
                <div class="acoes-section">
                    <button class="btn btn-primary" onclick="abrirModalAdicionarParticipante()">
                        + Adicionar Participante
                    </button>
                </div>
                
                <!-- Lista de Participantes -->
                <div class="participantes-section">
                    <h3>Participantes (${excursao.participantes.length})</h3>
                    <div id="lista-participantes-gerenciar">
                        ${renderParticipantes(excursao.participantes)}
                    </div>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

/**
 * Renderizar lista de participantes
 */
function renderParticipantes(participantes) {
    if (!participantes || participantes.length === 0) {
        return '<p class="empty-message">Nenhum participante inscrito ainda.</p>';
    }
    
    let html = '<div class="participantes-list">';
    
    participantes.forEach(p => {
        const statusClass = p.status_pagamento === 'pago' ? 'status-pago' : 
                          p.status_pagamento === 'parcial' ? 'status-parcial' : 'status-pendente';
        
        html += `
            <div class="participante-card">
                <div class="participante-info">
                    <h4>${p.cliente_nome}</h4>
                    <div class="participante-details">
                        <span>Valor Total: <strong>${formatCurrency(p.valor_total)}</strong></span>
                        <span>Pago: <strong>${formatCurrency(p.valor_pago)}</strong></span>
                        <span class="status-badge ${statusClass}">${p.status_pagamento}</span>
                        ${p.assento ? `<span>Assento: <strong>${p.assento}</strong></span>` : ''}
                    </div>
                    ${p.forma_pagamento ? `<small>Forma: ${p.forma_pagamento}</small>` : ''}
                    ${p.observacoes ? `<small class="obs">${p.observacoes}</small>` : ''}
                </div>
                <div class="participante-acoes">
                    <button class="btn btn-sm" onclick="editarParticipante(${p.id})">Editar</button>
                    <button class="btn btn-sm btn-danger" onclick="removerParticipante(${p.id})">Remover</button>
                </div>
            </div>
        `;
    });
    
    html += '</div>';
    return html;
}

/**
 * Fechar gerenciamento de excursão
 */
function fecharGerenciamentoExcursao() {
    const modal = document.getElementById('modal-gerenciar-excursao');
    if (modal) {
        modal.remove();
    }
    excursaoAtual = null;
    loadExcursoes();
}

/**
 * Abrir modal para adicionar participante
 */
async function abrirModalAdicionarParticipante() {
    // Buscar lista de clientes
    let clientes = [];
    try {
        clientes = await apiRequest('/clientes?ativo=true');
    } catch (error) {
        console.error('Erro ao carregar clientes:', error);
        showError('Erro ao carregar lista de clientes');
        return;
    }
    
    // Criar modal
    const modal = document.createElement('div');
    modal.id = 'modal-adicionar-participante';
    modal.className = 'modal active';
    
    modal.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h2>Adicionar Participante</h2>
                <span class="close" onclick="fecharModalAdicionarParticipante()">&times;</span>
            </div>
            <form id="form-adicionar-participante" onsubmit="salvarParticipante(event)">
                <div class="form-group">
                    <label for="participante-cliente">Cliente *</label>
                    <select id="participante-cliente" name="cliente_id" required>
                        <option value="">Selecione um cliente...</option>
                        ${clientes.map(c => `<option value="${c.id}">${c.nome} - ${c.cpf || 'Sem CPF'}</option>`).join('')}
                    </select>
                </div>
                
                <div class="form-row">
                    <div class="form-group">
                        <label for="participante-valor">Valor Total (R$) *</label>
                        <input type="number" id="participante-valor" name="valor_total" required min="0" step="0.01" value="${excursaoAtual.preco_medio_pessoa}">
                    </div>
                    
                    <div class="form-group">
                        <label for="participante-valor-pago">Valor Pago (R$)</label>
                        <input type="number" id="participante-valor-pago" name="valor_pago" min="0" step="0.01" value="0">
                    </div>
                </div>
                
                <div class="form-row">
                    <div class="form-group">
                        <label for="participante-forma-pagamento">Forma de Pagamento</label>
                        <select id="participante-forma-pagamento" name="forma_pagamento">
                            <option value="">Selecione...</option>
                            <option value="Dinheiro">Dinheiro</option>
                            <option value="PIX">PIX</option>
                            <option value="Cartão de Crédito">Cartão de Crédito</option>
                            <option value="Cartão de Débito">Cartão de Débito</option>
                            <option value="Transferência">Transferência Bancária</option>
                            <option value="Parcelado">Parcelado</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="participante-assento">Assento</label>
                        <input type="text" id="participante-assento" name="assento" placeholder="Ex: A15">
                    </div>
                </div>
                
                <div class="form-group">
                    <label for="participante-observacoes">Observações / Condições de Pagamento</label>
                    <textarea id="participante-observacoes" name="observacoes" rows="3" placeholder="Ex: Pagamento em 3x, vencimento 10/02, 10/03, 10/04"></textarea>
                </div>
                
                <div class="form-group">
                    <label>
                        <input type="checkbox" id="participante-confirmado" name="confirmado" value="true">
                        Inscrição confirmada
                    </label>
                </div>
                
                <div class="form-actions">
                    <button type="button" class="btn btn-secondary" onclick="fecharModalAdicionarParticipante()">Cancelar</button>
                    <button type="submit" class="btn btn-primary">Adicionar Participante</button>
                </div>
            </form>
        </div>
    `;
    
    document.body.appendChild(modal);
}

/**
 * Fechar modal de adicionar participante
 */
function fecharModalAdicionarParticipante() {
    const modal = document.getElementById('modal-adicionar-participante');
    if (modal) {
        modal.remove();
    }
}

/**
 * Salvar participante
 */
async function salvarParticipante(event) {
    event.preventDefault();
    
    const form = event.target;
    const formData = new FormData(form);
    
    const participanteData = {
        cliente_id: parseInt(formData.get('cliente_id')),
        valor_total: parseFloat(formData.get('valor_total')),
        valor_pago: parseFloat(formData.get('valor_pago') || 0),
        forma_pagamento: formData.get('forma_pagamento') || null,
        assento: formData.get('assento') || null,
        observacoes: formData.get('observacoes') || null,
        confirmado: formData.get('confirmado') === 'true'
    };
    
    // Determinar status de pagamento
    if (participanteData.valor_pago >= participanteData.valor_total) {
        participanteData.status_pagamento = 'pago';
    } else if (participanteData.valor_pago > 0) {
        participanteData.status_pagamento = 'parcial';
    } else {
        participanteData.status_pagamento = 'pendente';
    }
    
    try {
        await apiRequest(`/excursoes/${excursaoAtual.id}/participantes`, {
            method: 'POST',
            body: JSON.stringify(participanteData)
        });
        
        showSuccess('Participante adicionado com sucesso!');
        fecharModalAdicionarParticipante();
        
        // Recarregar gerenciamento
        abrirGerenciamentoExcursao(excursaoAtual.id);
    } catch (error) {
        console.error('Erro ao adicionar participante:', error);
        showError('Erro ao adicionar participante. Verifique os dados.');
    }
}

/**
 * Editar participante
 */
async function editarParticipante(participanteId) {
    const participante = excursaoAtual.participantes.find(p => p.id === participanteId);
    if (!participante) return;
    
    // Criar modal de edição
    const modal = document.createElement('div');
    modal.id = 'modal-editar-participante';
    modal.className = 'modal active';
    
    modal.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h2>Editar Participante - ${participante.cliente_nome}</h2>
                <span class="close" onclick="fecharModalEditarParticipante()">&times;</span>
            </div>
            <form id="form-editar-participante" onsubmit="atualizarParticipante(event, ${participanteId})">
                <div class="form-row">
                    <div class="form-group">
                        <label for="edit-valor-total">Valor Total (R$) *</label>
                        <input type="number" id="edit-valor-total" name="valor_total" required min="0" step="0.01" value="${participante.valor_total}">
                    </div>
                    
                    <div class="form-group">
                        <label for="edit-valor-pago">Valor Pago (R$)</label>
                        <input type="number" id="edit-valor-pago" name="valor_pago" min="0" step="0.01" value="${participante.valor_pago}">
                    </div>
                </div>
                
                <div class="form-row">
                    <div class="form-group">
                        <label for="edit-forma-pagamento">Forma de Pagamento</label>
                        <select id="edit-forma-pagamento" name="forma_pagamento">
                            <option value="">Selecione...</option>
                            <option value="Dinheiro" ${participante.forma_pagamento === 'Dinheiro' ? 'selected' : ''}>Dinheiro</option>
                            <option value="PIX" ${participante.forma_pagamento === 'PIX' ? 'selected' : ''}>PIX</option>
                            <option value="Cartão de Crédito" ${participante.forma_pagamento === 'Cartão de Crédito' ? 'selected' : ''}>Cartão de Crédito</option>
                            <option value="Cartão de Débito" ${participante.forma_pagamento === 'Cartão de Débito' ? 'selected' : ''}>Cartão de Débito</option>
                            <option value="Transferência" ${participante.forma_pagamento === 'Transferência' ? 'selected' : ''}>Transferência Bancária</option>
                            <option value="Parcelado" ${participante.forma_pagamento === 'Parcelado' ? 'selected' : ''}>Parcelado</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="edit-assento">Assento</label>
                        <input type="text" id="edit-assento" name="assento" value="${participante.assento || ''}" placeholder="Ex: A15">
                    </div>
                </div>
                
                <div class="form-group">
                    <label for="edit-observacoes">Observações / Condições de Pagamento</label>
                    <textarea id="edit-observacoes" name="observacoes" rows="3">${participante.observacoes || ''}</textarea>
                </div>
                
                <div class="form-group">
                    <label>
                        <input type="checkbox" id="edit-confirmado" name="confirmado" value="true" ${participante.confirmado ? 'checked' : ''}>
                        Inscrição confirmada
                    </label>
                </div>
                
                <div class="form-actions">
                    <button type="button" class="btn btn-secondary" onclick="fecharModalEditarParticipante()">Cancelar</button>
                    <button type="submit" class="btn btn-primary">Salvar Alterações</button>
                </div>
            </form>
        </div>
    `;
    
    document.body.appendChild(modal);
}

/**
 * Fechar modal de editar participante
 */
function fecharModalEditarParticipante() {
    const modal = document.getElementById('modal-editar-participante');
    if (modal) {
        modal.remove();
    }
}

/**
 * Atualizar participante
 */
async function atualizarParticipante(event, participanteId) {
    event.preventDefault();
    
    const form = event.target;
    const formData = new FormData(form);
    
    const participanteData = {
        valor_total: parseFloat(formData.get('valor_total')),
        valor_pago: parseFloat(formData.get('valor_pago') || 0),
        forma_pagamento: formData.get('forma_pagamento') || null,
        assento: formData.get('assento') || null,
        observacoes: formData.get('observacoes') || null,
        confirmado: formData.get('confirmado') === 'true'
    };
    
    try {
        await apiRequest(`/participantes/${participanteId}`, {
            method: 'PUT',
            body: JSON.stringify(participanteData)
        });
        
        showSuccess('Participante atualizado com sucesso!');
        fecharModalEditarParticipante();
        
        // Recarregar gerenciamento
        abrirGerenciamentoExcursao(excursaoAtual.id);
    } catch (error) {
        console.error('Erro ao atualizar participante:', error);
        showError('Erro ao atualizar participante.');
    }
}

/**
 * Remover participante
 */
async function removerParticipante(participanteId) {
    const participante = excursaoAtual.participantes.find(p => p.id === participanteId);
    if (!participante) return;
    
    if (!confirm(`Tem certeza que deseja remover ${participante.cliente_nome} da excursão?`)) {
        return;
    }
    
    try {
        await apiRequest(`/participantes/${participanteId}`, {
            method: 'DELETE'
        });
        
        showSuccess('Participante removido com sucesso!');
        
        // Recarregar gerenciamento
        abrirGerenciamentoExcursao(excursaoAtual.id);
    } catch (error) {
        console.error('Erro ao remover participante:', error);
        showError('Erro ao remover participante.');
    }
}
