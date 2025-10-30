"""
AI Client - Factory für AI Provider
"""

import os
import logging

logger = logging.getLogger(__name__)


def get_ai_provider(provider_name=None):
    """
    Factory-Funktion zum Erstellen des AI Providers
    
    Args:
        provider_name: 'openrouter' oder 'huggingface' (default: aus .env)
        
    Returns:
        AI Provider Instanz
    """
    if provider_name is None:
        provider_name = os.getenv('AI_PROVIDER', 'openrouter').lower()
    
    if provider_name == 'openrouter':
        from .openrouter_provider import OpenRouterProvider
        return OpenRouterProvider()
    elif provider_name == 'huggingface' or provider_name == 'hf':
        from .hf_provider import HuggingFaceProvider
        return HuggingFaceProvider()
    else:
        logger.warning(f"Unbekannter Provider '{provider_name}' - nutze OpenRouter")
        from .openrouter_provider import OpenRouterProvider
        return OpenRouterProvider()


class AIProvider:
    """Basisklasse für AI Provider"""
    
    def chat_complete(self, messages):
        """Chat mit AI - zu implementieren von Subklassen"""
        raise NotImplementedError
    
    def analyze_intent(self, text):
        """Analysiere Intent - zu implementieren von Subklassen"""
        raise NotImplementedError
