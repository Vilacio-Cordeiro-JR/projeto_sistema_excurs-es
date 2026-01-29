/**
 * Gerenciamento de Excursões
 */

/**
 * Carregar lista de excursões
 */
async function loadExcursoes() {
    const listaExcursoes = document.getElementById('lista-excursoes');
    
    if (!listaExcursoes) return;
    
    listaExcursoes.innerHTML = '<div class="loading-spinner"></div>';
    
    try {
        const excursoes = await apiRequest('/excursoes');
        renderExcursoesTable(excursoes);
    } catch (error) {
        listaExcursoes.innerHTML = '<p class="error-message">Erro ao carregar excursões. Verifique se a API está rodando.</p>';
        console.error('Erro ao carregar excursões:', error);
    }
}

/**
 * Renderizar tabela de excursões
 */
function renderExcursoesTable(excursoes) {
    const listaExcursoes = document.getElementById('lista-excursoes');
    
    if (!excursoes || excursoes.length === 0) {
        listaExcursoes.innerHTML = '<p class="empty-message">Nenhuma excursão cadastrada.</p>';
        return;
    }
    
    const rows = excursoes.map(excursao => {
        const vagasDisponiveis = excursao.vagas_total - excursao.vagas_ocupadas;
        return `
            <tr>
                <td>${excursao.id}</td>
                <td>${excursao.nome}</td>
                <td>${formatDate(excursao.data_inicio)}</td>
                <td>${formatDate(excursao.data_fim)}</td>
                <td>${vagasDisponiveis}/${excursao.vagas_total}</td>
                <td>${formatCurrency(excursao.preco_medio_pessoa)}</td>
                <td><span class="badge badge-${excursao.status}">${excursao.status}</span></td>
                <td>
                    <button class="btn btn-sm" onclick="verExcursao(${excursao.id})">Ver</button>
                    <button class="btn btn-sm" onclick="editarExcursao(${excursao.id})">Editar</button>
                    <button class="btn btn-sm btn-danger" onclick="excluirExcursao(${excursao.id})">Excluir</button>
                </td>
            </tr>
        `;
    }).join('');
    
    listaExcursoes.innerHTML = `
        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Nome</th>
                    <th>Data Início</th>
                    <th>Data Fim</th>
                    <th>Vagas</th>
                    <th>Preço</th>
                    <th>Status</th>
                    <th>Ações</th>
                </tr>
            </thead>
            <tbody>${rows}</tbody>
        </table>
    `;
}

/**
 * Carregar lista de padrões de excursões
 */
async function loadPadroes() {
    const listaPadroes = document.getElementById('lista-padroes');
    listaPadroes.innerHTML = '<p class="loading">Carregando padrões...</p>';
    
    try {
        const padroes = await apiRequest('/excursoes-padrao');
        renderPadroesGrid(padroes);
    } catch (error) {
        listaPadroes.innerHTML = '<p>Erro ao carregar padrões. Verifique se a API está rodando.</p>';
        console.error('Erro ao carregar padrões:', error);
    }
}

/**
 * Renderizar grid de padrões
 */
function renderPadroesGrid(padroes) {
    const listaPadroes = document.getElementById('lista-padroes');
    
    if (!padroes || padroes.length === 0) {
        listaPadroes.innerHTML = '<p>Nenhum padrão cadastrado.</p>';
        return;
    }
    
    let html = '<div class="padroes-grid">';
    
    padroes.forEach(padrao => {
        html += `
            <div class="card">
                <h3>${padrao.nome}</h3>
                <p><strong>Destino:</strong> ${padrao.destino || '-'}</p>
                <p><strong>Duração:</strong> ${padrao.duracao_dias || '-'} dias</p>
                <p><strong>Preço Base:</strong> ${formatCurrency(padrao.preco_base || 0)}</p>
                <p class="text-secondary">${padrao.descricao || ''}</p>
                <div class="card-actions">
                    <button class="btn btn-sm" onclick="criarExcursaoDoPadrao(${padrao.id})">Criar Excursão</button>
                    <button class="btn btn-sm" onclick="editarPadrao(${padrao.id})">Editar</button>
                </div>
            </div>
        `;
    });
    
    html += '</div>';
    
    listaPadroes.innerHTML = html;
}

/**
 * Ver detalhes da excursão
 */
async function verExcursao(id) {
    abrirGerenciamentoExcursao(id);
}

/**
 * Editar excursão
 */
async function editarExcursao(id) {
    console.log('Editar excursão:', id);
    // TODO: Abrir modal com formulário de edição
}

/**
 * Excluir excursão
 */
async function excluirExcursao(id) {
    if (!confirm('Tem certeza que deseja excluir esta excursão?')) {
        return;
    }
    
    try {
        clearCache('/excursoes'); // Limpar cache antes de excluir
        await apiRequest(`/excursoes/${id}`, {
            method: 'DELETE'
        });
        
        showSuccess('Excursão excluída com sucesso!');
        loadExcursoes();
    } catch (error) {
        showError('Erro ao excluir excursão');
    }
}

/**
 * Criar excursão a partir de padrão
 */
async function criarExcursaoDoPadrao(padraoId) {
    console.log('Criar excursão do padrão:', padraoId);
    // TODO: Abrir modal com formulário pré-preenchido do padrão
}

/**
 * Editar padrão
 */
async function editarPadrao(id) {
    console.log('Editar padrão:', id);
    // TODO: Abrir modal com formulário de edição
}

// Configurar botões
document.getElementById('btn-nova-excursao')?.addEventListener('click', function() {
    console.log('Nova excursão');
    // TODO: Abrir modal com formulário
});

document.getElementById('btn-novo-padrao')?.addEventListener('click', function() {
    console.log('Novo padrão');
    // TODO: Abrir modal com formulário
});
