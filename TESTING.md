# 🧪 Testing Guide - AdonisAI

## Schnell-Test (2 Minuten)

### 1. Installation testen
```bash
python3 --version  # ≥ 3.9
pip list | grep telegram  # python-telegram-bot vorhanden?
python -c "from src.bot.telegram_bot_ssl_fixed import AdonisBot; print('✅')"
```

### 2. Config testen
```bash
cat .env | grep -E "TELEGRAM_BOT_TOKEN|OPENROUTER_API_KEY"
# Beide sollten Werte haben (nicht leer)
```

### 3. Bot starten
```bash
source venv/bin/activate
python start_ssl_fixed.py

# Erwartete Ausgabe:
# ✅ Bot läuft und wartet auf Nachrichten!
```

---

## Feature Tests in Telegram

### Basic Commands
```
Sende im Telegram-Chat mit deinem Bot:

/start
→ ✅ Begrüßung mit Übersicht

/help
→ ✅ Hilfe-Text mit allen Commands

/myid
→ ✅ Deine Telegram User-ID

/info
→ ✅ Bot-Informationen

/features
→ ✅ Feature-Liste
```

### Calendar Commands (Mock)
```
/termine
→ ✅ 4 Mock-Events werden angezeigt

/heute
→ ✅ Heutige Termine (sollte Mock-Events filtern)

/morgen
→ ✅ Morgige Termine

/woche
→ ✅ Wochenübersicht
```

### AI Interaction
```
Hallo!
→ ✅ Bot antwortet mit AI-generiertem Text

Was ist 2+2?
→ ✅ Bot rechnet: "4"

Erzähl mir einen Witz
→ ✅ Bot erzählt Witz

[Mehrere Nachrichten hintereinander]
→ ✅ Bot behält Context (erinnert sich an vorherige Nachrichten)
```

### Admin Commands (nur wenn ADMIN_USER_ID = deine ID)
```
/stats
→ ✅ Statistiken (Nachrichten, Users, etc.)

/forget
→ ✅ "Context gelöscht" → Bot vergisst Konversation

/shutdown
→ ✅ Bot stoppt (nur für Admin)
```

---

## Google Calendar Tests

**Voraussetzung:** `CALENDAR_PROVIDER=google` in .env + credentials.json vorhanden

### OAuth Flow (Erstmalig)
```bash
# 1. Bot starten
python start_ssl_fixed.py

# 2. In Telegram
/termine

# Erwartung:
# → "Bitte autorisiere den Zugriff auf Google Calendar"
# → Browser öffnet sich
# → Google Login
# → "Allow" klicken
# → token.pickle wird erstellt
# → Termine werden angezeigt
```

### CRUD Tests (nach OAuth)
```
# Create
Erstelle Termin morgen 14 Uhr Team Meeting
→ ✅ "Termin erstellt: Team Meeting am [Datum]"

# Read
/termine
→ ✅ Neuer Termin erscheint in Liste

# Update
Verschiebe Team Meeting auf 15 Uhr
→ ✅ "Termin verschoben"

# Delete
Lösche Team Meeting
→ ✅ "Termin gelöscht"
/termine
→ ✅ Termin nicht mehr in Liste
```

---

## Unit Tests (wenn implementiert)

```bash
# pytest installieren
pip install pytest pytest-cov

# Alle Tests laufen
pytest tests/ -v

# Mit Coverage
pytest tests/ --cov=src --cov-report=html

# Spezifische Tests
pytest tests/test_calendar.py
pytest tests/test_ai_provider.py
```

---

## Performance Tests

### Response Time
```bash
# Zeit messen für Bot-Antwort
time echo "/start" | python test_response.py

# Sollte < 2 Sekunden sein
```

### Memory Usage
```bash
# Während Bot läuft
ps aux | grep python | grep start_ssl_fixed

# RSS sollte < 200MB sein
```

### Load Test (optional)
```bash
# 100 Nachrichten senden
for i in {1..100}; do
    echo "Test $i" | python send_message.py
    sleep 0.1
done

# Bot sollte alle verarbeiten ohne Crash
```

---

## SSL/Network Tests

### Corporate Network (Zscaler etc.)
```bash
# Mit SSL-Fix
python start_ssl_fixed.py
→ ✅ Sollte funktionieren

# Ohne SSL-Fix
python start_bot.py
→ ❌ SSL Error erwartet (OK, dann SSL-Fix nutzen)
```

### Normale Netzwerke
```bash
# Beide sollten funktionieren
python start_bot.py
python start_ssl_fixed.py
```

---

## Error Handling Tests

### Bot verhält sich korrekt bei:

**Fehlende .env**
```bash
mv .env .env.backup
python start_ssl_fixed.py
→ ✅ "❌ .env Datei nicht gefunden!"
mv .env.backup .env
```

**Falscher Token**
```bash
# In .env: TELEGRAM_BOT_TOKEN=invalid
python start_ssl_fixed.py
→ ✅ "❌ Invalid token"
```

**Keine Internet-Verbindung**
```bash
# WLAN aus
python start_ssl_fixed.py
→ ✅ "❌ Verbindung fehlgeschlagen"
```

**Calendar API Limit**
```bash
# 100+ Anfragen in kurzer Zeit
→ ✅ Bot sollte Rate Limit Error abfangen
```

---

## WhatsApp Tests (wenn reaktiviert)

### Bridge Test
```bash
cd on_hold/whatsapp_bridge
npm install
node server.js

# In anderem Terminal
curl http://localhost:3000/health
→ ✅ {"status":"ok","whatsapp_ready":true}
```

### QR Code Scan
```bash
node server.js
→ ✅ QR Code erscheint im Terminal
→ Mit Handy scannen (WhatsApp → Linked Devices)
→ ✅ "Client is ready!"
```

### Message Test
```bash
# Python Bot starten
python -m on_hold.whatsapp_bot

# WhatsApp Nachricht senden
→ ✅ Bot empfängt Nachricht
→ ✅ Bot antwortet
```

---

## Logging & Debugging

### Logs prüfen
```bash
# Bot-Logs
tail -f bot.log

# WhatsApp Bridge Logs
tail -f on_hold/whatsapp_bridge/logs/bridge.log

# Alle Errors
grep ERROR bot.log
```

### Debug Mode
```python
# In start_ssl_fixed.py ändern:
logging.basicConfig(level=logging.DEBUG)  # statt INFO

# Bot starten → Detaillierte Logs
```

---

## Checkliste: Alle Tests bestanden?

### Basis
- [ ] Python Import funktioniert
- [ ] Bot startet ohne Fehler
- [ ] `/start` funktioniert in Telegram
- [ ] AI antwortet auf Nachrichten

### Calendar
- [ ] Mock Calendar zeigt 4 Events
- [ ] `/termine`, `/heute`, `/morgen` funktionieren
- [ ] Google OAuth (falls getestet)
- [ ] Termin erstellen/löschen (falls Google)

### Features
- [ ] Context wird beibehalten
- [ ] Admin Commands (falls Admin)
- [ ] Voice Messages (falls implementiert)
- [ ] Error Handling

### Performance
- [ ] Response Time < 2s
- [ ] Memory < 200MB
- [ ] Keine Memory Leaks bei langer Laufzeit

### Netzwerk
- [ ] Funktioniert im Corporate Network (SSL-Fix)
- [ ] Funktioniert in normalem Netzwerk

**Alle ✅ → Produktionsreif! 🚀**

---

## Regression Tests (nach Code-Änderungen)

```bash
# 1. Quick Smoke Test
./quick_test.sh  # Falls vorhanden

# 2. Alle Feature-Tests wiederholen
# (siehe oben)

# 3. Logs auf neue Errors prüfen
grep ERROR bot.log | tail -20

# 4. Memory Leak Check
# Bot 1 Stunde laufen lassen
# ps aux → RSS sollte stabil bleiben
```

---

## Test-Automatisierung (TODO)

```python
# tests/test_telegram_bot.py
import pytest
from src.bot.telegram_bot_ssl_fixed import AdonisBot

def test_bot_initialization():
    bot = AdonisBot(token="test_token")
    assert bot is not None
    
def test_start_command():
    # Mock Telegram Update
    # Assert response enthält "Hallo"
    pass

# Etc.
```

---

**Tipp:** Erstelle eine `test_checklist.md` und hake ab nach jedem Release! ✅
