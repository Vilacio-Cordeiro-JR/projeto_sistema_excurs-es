/**
 * Common.js - Funções compartilhadas e inicialização
 */

const API_BASE_URL = 'http://localhost:5000/api';

// Cache de dados para evitar requisições repetidas
const dataCache = {
    clientes: null,
    excursoes: null,
    timestamp: {}
};

const CACHE_DURATION = 30000; // 30 segundos

/**
 * Fazer requisição à API com cache e timeout
 */
async function apiRequest(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const cacheKey = endpoint;
    
    // Verificar cache para requisições GET
    if (!options.method || options.method === 'GET') {
        const cached = dataCache[cacheKey];
        const timestamp = dataCache.timestamp[cacheKey];
        
        if (cached && timestamp && (Date.now() - timestamp < CACHE_DURATION)) {
            return cached;
        }
    }
    
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
        },
        signal: AbortSignal.timeout(10000) // 10s timeout
    };
    
    const finalOptions = { ...defaultOptions, ...options };
    
    try {
        const response = await fetch(url, finalOptions);
        
        if (!response.ok) {
            throw new Error(`Erro HTTP: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Salvar no cache para requisições GET
        if (!options.method || options.method === 'GET') {
            dataCache[cacheKey] = data;
            dataCache.timestamp[cacheKey] = Date.now();
        }
        
        return data;
    } catch (error) {
        console.error('Erro na requisição:', error);
        throw error;
    }
}

/**
 * Limpar cache de dados
 */
function clearCache(key) {
    if (key) {
        delete dataCache[key];
        delete dataCache.timestamp[key];
    } else {
        dataCache.clientes = null;
        dataCache.excursoes = null;
        dataCache.timestamp = {};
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
