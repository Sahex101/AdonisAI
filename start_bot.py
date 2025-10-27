#!/usr/bin/env python3
"""
AdonisAI - Bot Starter
Startet den Telegram Bot mit SSL-Fix
"""

import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

# Projektverzeichnis zum Python Path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.bot.telegram_bot import AdonisBot

# Logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def main():
    """Haupteinstiegspunkt"""
    
    print("""
    ╔═══════════════════════════════════════════════╗
    ║                                               ║
    ║          🤖  AdonisAI v0.1.0  🤖              ║
    ║                                               ║
    ║      Persönlicher KI-Assistent                ║
    ║      (mit SSL-Fix & Context Memory)           ║
    ║                                               ║
    ╚═══════════════════════════════════════════════╝
    """)
    
    logger.info("🔧 Initialisierung...")
    
    # Lade .env
    env_path = project_root / '.env'
    if not env_path.exists():
        logger.error("❌ .env Datei nicht gefunden!")
        sys.exit(1)
    
    load_dotenv(env_path)
    logger.info("✅ Umgebungsvariablen geladen")
    
    # Token validieren
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    if not token:
        logger.error("❌ TELEGRAM_BOT_TOKEN nicht in .env gesetzt!")
        sys.exit(1)
    
    logger.info("✅ Konfiguration validiert")
    
    # Verzeichnisse prüfen
    data_dir = project_root / 'data'
    data_dir.mkdir(exist_ok=True)
    
    contexts_dir = data_dir / 'contexts'
    contexts_dir.mkdir(exist_ok=True)
    
    logger.info("✅ Verzeichnisse überprüft")
    
    try:
        # Bot erstellen
        bot = AdonisBot(
            token=token,
            use_ai=True,
            use_calendar=True
        )
        logger.info("✅ Bot erfolgreich initialisiert")
        
        # Bot starten
        logger.info("🚀 Bot wird gestartet...")
        bot.run()
        
    except KeyboardInterrupt:
        logger.info("\n👋 Bot wurde durch Benutzer beendet")
    except Exception as e:
        logger.error(f"❌ Fehler beim Starten des Bots: {e}")
        logger.exception("Vollständiger Stacktrace:")
        sys.exit(1)


if __name__ == '__main__':
    main()
