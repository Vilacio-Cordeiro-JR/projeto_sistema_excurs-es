/**
 * Aplicação principal - Lemetur
 */

// Navegação entre páginas
document.addEventListener('DOMContentLoaded', function() {
    // Configurar navegação
    setupNavigation();
    
    // Carregar dashboard inicial
    loadDashboard();
});

/**
 * Configurar sistema de navegação
 */
function setupNavigation() {
    const navLinks = document.querySelectorAll('nav a[data-page]');
    
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const pageName = this.getAttribute('data-page');
            showPage(pageName);
        });
    });
}

/**
 * Mostrar página específica
 */
function showPage(pageName) {
    // Esconder todas as páginas
    const pages = document.querySelectorAll('.page');
    pages.forEach(page => page.classList.remove('active'));
    
    // Mostrar página selecionada
    const targetPage = document.getElementById(pageName);
    if (targetPage) {
        targetPage.classList.add('active');
        
        // Carregar dados da página
        switch(pageName) {
            case 'dashboard':
                loadDashboard();
                break;
            case 'clientes':
                loadClientes();
                break;
            case 'excursoes':
                loadExcursoes();
                break;
            case 'padroes':
                loadPadroes();
                break;
        }
    }
}

/**
 * Carregar dados do dashboard
 */
async function loadDashboard() {
    try {
        // Verificar se estamos na página do dashboard
        const totalClientesEl = document.getElementById('total-clientes');
        if (!totalClientesEl) {
            // Não estamos na página do dashboard, não fazer nada
            return;
        }
        
        // Aqui você fará chamadas à API para obter estatísticas
        // Por enquanto, valores de exemplo
        totalClientesEl.textContent = '0';
        document.getElementById('excursoes-ativas').textContent = '0';
        document.getElementById('vagas-disponiveis').textContent = '0';
        document.getElementById('receita-mensal').textContent = 'R$ 0,00';
        
        console.log('Dashboard carregado');
    } catch (error) {
        console.error('Erro ao carregar dashboard:', error);
    }
}

/**
 * Fazer requisição à API
 */
async function apiRequest(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
        }
    };
    
    const finalOptions = { ...defaultOptions, ...options };
    
    try {
        const response = await fetch(url, finalOptions);
        
        if (!response.ok) {
            throw new Error(`Erro HTTP: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Erro na requisição:', error);
        throw error;
    }
}

/**
 * Mostrar mensagem de erro
 */
function showError(message) {
    showNotification(message, 'error');
}

/**
 * Mostrar mensagem de sucesso
 */
function showSuccess(message) {
    showNotification(message, 'success');
}

/**
 * Mostrar notificação
 */
function showNotification(message, type = 'success') {
    // Remover notificações anteriores
    const oldNotifications = document.querySelectorAll('.notification');
    oldNotifications.forEach(n => n.remove());
    
    // Criar nova notificação
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Remover após 5 segundos
    setTimeout(() => {
        notification.style.opacity = '0';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

/**
 * Formatar data para exibição
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR');
}

/**
 * Formatar valor monetário
 */
function formatCurrency(value) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(value);
}
