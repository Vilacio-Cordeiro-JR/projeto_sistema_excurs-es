/**
 * Gerenciamento do Formulário de Excursão
 */

let custoClienteCounter = 0;
let custoAbrangenteCounter = 0;

/**
 * Abrir modal de cadastro de excursão
 */
function abrirModalExcursao() {
    const modal = document.getElementById('modal-excursao');
    modal.classList.add('active');
    document.getElementById('form-excursao').reset();
    document.getElementById('excursao-id').value = ''; // Limpar ID
    
    // Resetar título
    document.querySelector('#modal-excursao .modal-header h2').textContent = 'Cadastrar Nova Excursão';
    
    // Resetar contadores
    custoClienteCounter = 0;
    custoAbrangenteCounter = 0;
    
    // Limpar listas
    document.getElementById('custos-cliente-list').innerHTML = '';
    document.getElementById('custos-abrangentes-list').innerHTML = '';
    
    // Adicionar custos padrão
    adicionarCustoCliente('Ingresso', 50.00);
    adicionarCustoCliente('Hospedagem', 150.00);
    
    adicionarCustoAbrangente('Transporte (Ônibus)', 1500.00);
    adicionarCustoAbrangente('Guia', 400.00);
    adicionarCustoAbrangente('Motorista', 600.00);
    
    calcularCustoMedio();
}

/**
 * Fechar modal de cadastro de excursão
 */
function fecharModalExcursao() {
    const modal = document.getElementById('modal-excursao');
    modal.classList.remove('active');
}

/**
 * Adicionar item de custo por cliente
 */
function adicionarCustoCliente(nome = '', valor = 0) {
    const id = custoClienteCounter++;
    const container = document.getElementById('custos-cliente-list');
    
    const div = document.createElement('div');
    div.className = 'custo-item';
    div.id = `custo-cliente-${id}`;
    div.innerHTML = `
        <div class="form-group">
            <label>Descrição do Custo</label>
            <input type="text" class="custo-nome" placeholder="Ex: Ingresso, Hospedagem" value="${nome}" onchange="calcularCustoMedio()">
        </div>
        <div class="form-group">
            <label>Valor (R$)</label>
            <input type="number" class="custo-valor" min="0" step="0.01" placeholder="0,00" value="${valor}" onchange="calcularCustoMedio()">
        </div>
        <button type="button" class="btn-remove" onclick="removerCustoCliente(${id})" title="Remover">×</button>
    `;
    
    container.appendChild(div);
    calcularCustoMedio();
}

/**
 * Remover item de custo por cliente
 */
function removerCustoCliente(id) {
    const item = document.getElementById(`custo-cliente-${id}`);
    if (item) {
        item.remove();
        calcularCustoMedio();
    }
}

/**
 * Adicionar item de custo abrangente
 */
function adicionarCustoAbrangente(nome = '', valor = 0) {
    const id = custoAbrangenteCounter++;
    const container = document.getElementById('custos-abrangentes-list');
    
    const div = document.createElement('div');
    div.className = 'custo-item custo-abrangente';
    div.id = `custo-abrangente-${id}`;
    div.innerHTML = `
        <div class="form-group">
            <label>Descrição do Custo</label>
            <input type="text" class="custo-nome" placeholder="Ex: Transporte, Guia" value="${nome}" onchange="calcularCustoMedio()">
        </div>
        <div class="form-group">
            <label>Valor Total (R$)</label>
            <input type="number" class="custo-valor" min="0" step="0.01" placeholder="0,00" value="${valor}" onchange="calcularCustoMedio()">
        </div>
        <button type="button" class="btn-remove" onclick="removerCustoAbrangente(${id})" title="Remover">×</button>
    `;
    
    container.appendChild(div);
    calcularCustoMedio();
}

/**
 * Remover item de custo abrangente
 */
function removerCustoAbrangente(id) {
    const item = document.getElementById(`custo-abrangente-${id}`);
    if (item) {
        item.remove();
        calcularCustoMedio();
    }
}

/**
 * Calcular custo médio da excursão
 * Fórmula: custos por cliente + (custos abrangentes / número mínimo) + lucro por cliente
 */
function calcularCustoMedio() {
    // Obter valores base
    const minimoPessoas = parseFloat(document.getElementById('excursao-minimo')?.value || 0);
    const lucroPessoa = parseFloat(document.getElementById('excursao-lucro')?.value || 0);
    
    // Calcular total de custos por cliente
    let totalCustosCliente = 0;
    const custosCliente = document.querySelectorAll('#custos-cliente-list .custo-item');
    custosCliente.forEach(item => {
        const valor = parseFloat(item.querySelector('.custo-valor')?.value || 0);
        totalCustosCliente += valor;
    });
    
    // Calcular total de custos abrangentes
    let totalCustosAbrangentes = 0;
    const custosAbrangentes = document.querySelectorAll('#custos-abrangentes-list .custo-item');
    custosAbrangentes.forEach(item => {
        const valor = parseFloat(item.querySelector('.custo-valor')?.value || 0);
        totalCustosAbrangentes += valor;
    });
    
    // Calcular custo abrangente por pessoa
    const custoAbrangentePorPessoa = minimoPessoas > 0 ? totalCustosAbrangentes / minimoPessoas : 0;
    
    // Calcular preço final por pessoa
    const precoFinalPorPessoa = totalCustosCliente + custoAbrangentePorPessoa + lucroPessoa;
    
    // Atualizar display
    document.getElementById('total-custos-cliente').textContent = formatCurrency(totalCustosCliente);
    document.getElementById('total-custos-abrangentes').textContent = formatCurrency(totalCustosAbrangentes);
    document.getElementById('custo-abrangente-pessoa').textContent = formatCurrency(custoAbrangentePorPessoa);
    document.getElementById('lucro-pessoa-display').textContent = formatCurrency(lucroPessoa);
    document.getElementById('preco-final-pessoa').textContent = formatCurrency(precoFinalPorPessoa);
}

/**
 * Salvar excursão
 */
async function salvarExcursao(event) {
    event.preventDefault();
    
    const form = event.target;
    const excursaoId = document.getElementById('excursao-id').value;
    
    // Coletar dados básicos
    const nome = form.nome.value;
    const destino = form.destino.value;
    const dataInicio = form.data_inicio.value;
    const dataFim = form.data_fim.value;
    const minimoPessoas = parseInt(form.minimo_pessoas.value);
    const lucroPessoa = parseFloat(form.lucro_pessoa.value);
    
    // Validar datas
    if (dataInicio && dataFim && new Date(dataFim) < new Date(dataInicio)) {
        showError('A data de término deve ser maior ou igual à data de início');
        return;
    }
    
    // Coletar custos por cliente
    const custosCliente = [];
    document.querySelectorAll('#custos-cliente-list .custo-item').forEach(item => {
        const nomeItem = item.querySelector('.custo-nome').value;
        const valor = parseFloat(item.querySelector('.custo-valor').value || 0);
        if (nomeItem && valor > 0) {
            custosCliente.push({ nome: nomeItem, valor: valor });
        }
    });
    
    // Coletar custos abrangentes
    const custosAbrangentes = [];
    document.querySelectorAll('#custos-abrangentes-list .custo-item').forEach(item => {
        const nomeItem = item.querySelector('.custo-nome').value;
        const valor = parseFloat(item.querySelector('.custo-valor').value || 0);
        if (nomeItem && valor > 0) {
            custosAbrangentes.push({ nome: nomeItem, valor: valor });
        }
    });
    
    // Calcular totais
    const totalCustosCliente = custosCliente.reduce((sum, c) => sum + c.valor, 0);
    const totalCustosAbrangentes = custosAbrangentes.reduce((sum, c) => sum + c.valor, 0);
    const custoAbrangentePorPessoa = totalCustosAbrangentes / minimoPessoas;
    const precoFinal = totalCustosCliente + custoAbrangentePorPessoa + lucroPessoa;
    
    // Construir objeto de dados
    const excursaoData = {
        nome: nome,
        destino: destino,
        data_inicio: dataInicio,
        data_fim: dataFim,
        minimo_pessoas: minimoPessoas,
        lucro_por_pessoa: lucroPessoa,
        custos_cliente: custosCliente,
        custos_abrangentes: custosAbrangentes,
        total_custos_cliente: totalCustosCliente,
        total_custos_abrangentes: totalCustosAbrangentes,
        preco_final: precoFinal,
        preco_medio_pessoa: precoFinal,
        custos_por_cliente: totalCustosCliente,
        vagas_total: 50,
        status: 'planejada'
    };
    
    try {
        clearCache('/excursoes'); // Limpar cache
        
        let response;
        if (excursaoId) {
            // Atualizar excursão existente
            response = await apiRequest(`/excursoes/${excursaoId}`, {
                method: 'PUT',
                body: JSON.stringify(excursaoData)
            });
            showSuccess(`Excursão "${nome}" atualizada com sucesso!`);
        } else {
            // Criar nova excursão
            response = await apiRequest('/excursoes', {
                method: 'POST',
                body: JSON.stringify(excursaoData)
            });
            showSuccess(`Excursão "${nome}" criada com sucesso!`);
        }
        
        fecharModalExcursao();
        
        // Recarregar lista de excursões
        if (typeof loadExcursoes === 'function') {
            loadExcursoes();
        }
        
        // Abrir tela de gerenciamento se for criação
        if (!excursaoId && response.id) {
            setTimeout(() => {
                if (typeof abrirGerenciamentoExcursao === 'function') {
                    abrirGerenciamentoExcursao(response.id);
                }
            }, 500);
        }
    } catch (error) {
        console.error('Erro ao salvar excursão:', error);
        showError(excursaoId ? 'Erro ao atualizar excursão.' : 'Erro ao criar excursão.');
    }
}

// Atualizar botão de nova excursão
document.addEventListener('DOMContentLoaded', function() {
    const btnNovaExcursao = document.getElementById('btn-nova-excursao');
    if (btnNovaExcursao) {
        btnNovaExcursao.addEventListener('click', abrirModalExcursao);
    }
});

// Fechar modal ao clicar fora dele
window.addEventListener('click', function(event) {
    const modal = document.getElementById('modal-excursao');
    if (event.target === modal) {
        fecharModalExcursao();
    }
});
