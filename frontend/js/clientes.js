/**
 * Gerenciamento de Clientes
 */

/**
 * Carregar lista de clientes
 */
async function loadClientes() {
    const listaClientes = document.getElementById('lista-clientes');
    
    if (!listaClientes) return;
    
    listaClientes.innerHTML = '<div class="loading-spinner"></div>';
    
    try {
        const clientes = await apiRequest('/clientes');
        renderClientesTable(clientes);
    } catch (error) {
        listaClientes.innerHTML = '<p class="error-message">Erro ao carregar clientes. Verifique se a API está rodando.</p>';
        console.error('Erro ao carregar clientes:', error);
    }
}

/**
 * Renderizar tabela de clientes
 */
function renderClientesTable(clientes) {
    const listaClientes = document.getElementById('lista-clientes');
    
    if (!clientes || clientes.length === 0) {
        listaClientes.innerHTML = '<p class="empty-message">Nenhum cliente cadastrado.</p>';
        return;
    }
    
    const rows = clientes.map(cliente => `
        <tr>
            <td>${cliente.id}</td>
            <td>${cliente.nome}</td>
            <td>${cliente.cpf || '-'}</td>
            <td>${cliente.email || '-'}</td>
            <td>${cliente.celular || cliente.telefone || '-'}</td>
            <td>${cliente.cidade || '-'}</td>
            <td>
                <button class="btn btn-sm" onclick="editarCliente(${cliente.id})">Editar</button>
                <button class="btn btn-sm btn-danger" onclick="excluirCliente(${cliente.id})">Excluir</button>
            </td>
        </tr>
    `).join('');
    
    listaClientes.innerHTML = `
        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Nome</th>
                    <th>CPF</th>
                    <th>Email</th>
                    <th>Telefone</th>
                    <th>Cidade</th>
                    <th>Ações</th>
                </tr>
            </thead>
            <tbody>${rows}</tbody>
        </table>
    `;
}

/**
 * Criar novo cliente
 */
async function criarCliente(dadosCliente) {
    try {
        clearCache('/clientes'); // Limpar cache antes de criar
        const response = await apiRequest('/clientes', {
            method: 'POST',
            body: JSON.stringify(dadosCliente)
        });
        
        showSuccess('Cliente criado com sucesso!');
        loadClientes();
        return response;
    } catch (error) {
        showError('Erro ao criar cliente');
        throw error;
    }
}

/**
 * Editar cliente
 */
async function editarCliente(id) {
    // TODO: Abrir modal com formulário de edição
    console.log('Editar cliente:', id);
}

/**
 * Excluir cliente
 */
async function excluirCliente(id) {
    if (!confirm('Tem certeza que deseja excluir este cliente?')) {
        return;
    }
    
    try {
        clearCache('/clientes'); // Limpar cache antes de excluir
        await apiRequest(`/clientes/${id}`, {
            method: 'DELETE'
        });
        
        showSuccess('Cliente excluído com sucesso!');
        loadClientes();
    } catch (error) {
        showError('Erro ao excluir cliente');
    }
}

/**
 * Abrir modal de cadastro de cliente
 */
function abrirModalCliente() {
    const modal = document.getElementById('modal-cliente');
    modal.classList.add('active');
    document.getElementById('form-cliente').reset();
}

/**
 * Fechar modal de cadastro de cliente
 */
function fecharModalCliente() {
    const modal = document.getElementById('modal-cliente');
    modal.classList.remove('active');
}

/**
 * Salvar novo cliente
 */
async function salvarCliente(event) {
    event.preventDefault();
    
    const form = event.target;
    const formData = new FormData(form);
    
    // Construir objeto com dados do cliente
    const clienteData = {
        nome: formData.get('nome'),
        cpf: formData.get('cpf'),
        data_nascimento: formData.get('data_nascimento') || null,
        telefone: formData.get('telefone'),
        celular: formData.get('celular'),
        email: formData.get('email'),
        endereco: formData.get('endereco'),
        cidade: formData.get('cidade'),
        estado: formData.get('estado'),
        cep: formData.get('cep')
    };
    
    // Remover campos vazios
    Object.keys(clienteData).forEach(key => {
        if (clienteData[key] === '' || clienteData[key] === null) {
            delete clienteData[key];
        }
    });
    
    try {
        const response = await criarCliente(clienteData);
        console.log('Cliente criado:', response);
        
        // Fechar modal e recarregar lista
        fecharModalCliente();
        showSuccess('Cliente cadastrado com sucesso!');
        loadClientes();
    } catch (error) {
        console.error('Erro ao salvar cliente:', error);
        showError('Erro ao cadastrar cliente. Verifique os dados e tente novamente.');
    }
}

/**
 * Formatar CPF enquanto digita
 */
function formatarCPF(input) {
    let value = input.value.replace(/\D/g, '');
    
    if (value.length <= 11) {
        value = value.replace(/(\d{3})(\d)/, '$1.$2');
        value = value.replace(/(\d{3})(\d)/, '$1.$2');
        value = value.replace(/(\d{3})(\d{1,2})$/, '$1-$2');
    }
    
    input.value = value;
}

/**
 * Formatar CEP enquanto digita
 */
function formatarCEP(input) {
    let value = input.value.replace(/\D/g, '');
    
    if (value.length <= 8) {
        value = value.replace(/(\d{5})(\d)/, '$1-$2');
    }
    
    input.value = value;
}

/**
 * Formatar telefone enquanto digita
 */
function formatarTelefone(input) {
    let value = input.value.replace(/\D/g, '');
    
    if (value.length <= 10) {
        // Telefone fixo: (00) 0000-0000
        value = value.replace(/(\d{2})(\d)/, '($1) $2');
        value = value.replace(/(\d{4})(\d)/, '$1-$2');
    } else {
        // Celular: (00) 00000-0000
        value = value.replace(/(\d{2})(\d)/, '($1) $2');
        value = value.replace(/(\d{5})(\d)/, '$1-$2');
    }
    
    input.value = value;
}

// Configurar botão de novo cliente
document.getElementById('btn-novo-cliente')?.addEventListener('click', abrirModalCliente);

// Adicionar formatação automática nos campos
document.addEventListener('DOMContentLoaded', function() {
    const cpfInput = document.getElementById('cpf');
    const cepInput = document.getElementById('cep');
    const telefoneInput = document.getElementById('telefone');
    const celularInput = document.getElementById('celular');
    
    if (cpfInput) {
        cpfInput.addEventListener('input', function() { formatarCPF(this); });
    }
    
    if (cepInput) {
        cepInput.addEventListener('input', function() { formatarCEP(this); });
    }
    
    if (telefoneInput) {
        telefoneInput.addEventListener('input', function() { formatarTelefone(this); });
    }
    
    if (celularInput) {
        celularInput.addEventListener('input', function() { formatarTelefone(this); });
    }
});

// Fechar modal ao clicar fora dele
window.addEventListener('click', function(event) {
    const modal = document.getElementById('modal-cliente');
    if (event.target === modal) {
        fecharModalCliente();
    }
});
