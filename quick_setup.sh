#!/bin/bash
# Quick Setup Script für AdonisAI
# Automatisiert die Grundinstallation

set -e  # Bei Fehler stoppen

echo "🚀 AdonisAI Setup wird gestartet..."

# 1. Python Version prüfen
echo ""
echo "📌 Schritt 1/5: Python Version prüfen"
PYTHON_VERSION=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
REQUIRED_VERSION="3.9"

if (( $(echo "$PYTHON_VERSION >= $REQUIRED_VERSION" | bc -l) )); then
    echo "✅ Python $PYTHON_VERSION gefunden (>= $REQUIRED_VERSION)"
else
    echo "❌ Python $PYTHON_VERSION ist zu alt (benötigt >= $REQUIRED_VERSION)"
    echo "Bitte Python upgraden: https://www.python.org/downloads/"
    exit 1
fi

# 2. Virtual Environment erstellen
echo ""
echo "📌 Schritt 2/5: Virtual Environment erstellen"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual Environment erstellt"
else
    echo "ℹ️  Virtual Environment existiert bereits"
fi

# 3. Virtual Environment aktivieren
echo ""
echo "📌 Schritt 3/5: Virtual Environment aktivieren"
source venv/bin/activate
echo "✅ Virtual Environment aktiviert"

# 4. Dependencies installieren
echo ""
echo "📌 Schritt 4/5: Dependencies installieren"
pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet
echo "✅ Dependencies installiert"

# 5. .env prüfen
echo ""
echo "📌 Schritt 5/5: Konfiguration prüfen"
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "⚠️  .env erstellt von .env.example"
        echo "❗ WICHTIG: Trage deine Tokens in .env ein!"
        echo "   → TELEGRAM_BOT_TOKEN"
        echo "   → OPENROUTER_API_KEY"
    else
        echo "❌ Keine .env.example gefunden!"
        echo "Erstelle .env manuell oder siehe HANDOVER.md"
        exit 1
    fi
else
    # Prüfe ob Tokens gesetzt sind
    if grep -q "TELEGRAM_BOT_TOKEN=.*[^[:space:]]" .env && \
       ! grep -q "TELEGRAM_BOT_TOKEN=$" .env && \
       ! grep -q "TELEGRAM_BOT_TOKEN=DEIN_TOKEN_HIER" .env; then
        echo "✅ TELEGRAM_BOT_TOKEN ist gesetzt"
    else
        echo "⚠️  TELEGRAM_BOT_TOKEN fehlt in .env"
    fi
    
    if grep -q "OPENROUTER_API_KEY=.*[^[:space:]]" .env && \
       ! grep -q "OPENROUTER_API_KEY=$" .env && \
       ! grep -q "OPENROUTER_API_KEY=DEIN_API_KEY" .env; then
        echo "✅ OPENROUTER_API_KEY ist gesetzt"
    else
        echo "⚠️  OPENROUTER_API_KEY fehlt in .env"
    fi
fi

# Fertig!
echo ""
echo "🎉 Setup abgeschlossen!"
echo ""
echo "📋 Nächste Schritte:"
echo "1. Trage deine Tokens in .env ein (falls nicht schon geschehen)"
echo "   nano .env"
echo ""
echo "2. Bot starten:"
echo "   source venv/bin/activate"
echo "   python start_ssl_fixed.py"
echo ""
echo "3. In Telegram testen:"
echo "   → Bot suchen"
echo "   → /start senden"
echo ""
echo "📖 Vollständige Anleitung: HANDOVER.md"
