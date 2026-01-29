"""
Configurações do projeto
"""
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

class Config:
    """Configurações gerais do sistema"""
    
    # Banco de dados
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./lemetur.db")
    
    # API
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", 5000))
    DEBUG = os.getenv("DEBUG", "False") == "True"  # Desabilitado por padrão
    
    # Segurança
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    
    # CORS
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
    
    # Empresa
    EMPRESA_NOME = "Lemetur"
    EMPRESA_CNPJ = os.getenv("EMPRESA_CNPJ", "")
    EMPRESA_TELEFONE = os.getenv("EMPRESA_TELEFONE", "")
    EMPRESA_EMAIL = os.getenv("EMPRESA_EMAIL", "")
