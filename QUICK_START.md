# 🚀 AdonisAI Quick Start Guide

**Datum:** 3. November 2025  
**Status:** Setup auf persönlichem Laptop

---

## ✅ Was bereits erledigt ist

- ✅ Python 3.10.12 installiert
- ✅ Git konfiguriert
- ✅ Repository geklont
- ✅ Virtual Environment erstellt (`venv/`)
- ✅ Alle Dependencies installiert
- ✅ `.env` Datei erstellt

---

## 📝 JETZT AUSFÜLLEN: .env Konfiguration

Die `.env` Datei ist bereits in VS Code geöffnet. Fülle folgende Werte aus:

### 1️⃣ **TELEGRAM_BOT_TOKEN** (ERFORDERLICH)

**So bekommst du den Token:**
1. Öffne Telegram
2. Suche nach `@BotFather`
3. Sende `/newbot`
4. Gib einen Namen und Username für deinen Bot ein
5. **Kopiere den Token** (sieht aus wie: `123456789:ABCdefGHI...`)
6. Füge ihn in `.env` ein:
   ```
   TELEGRAM_BOT_TOKEN=DEIN_TOKEN_HIER
   ```

### 2️⃣ **ADMIN_USER_ID** (ERFORDERLICH)

**So findest du deine Telegram User-ID:**
1. Suche in Telegram nach `@userinfobot`
2. Starte den Bot
3. **Kopiere deine ID** (z.B. `6451279900`)
4. Füge sie in `.env` ein:
   ```
   ADMIN_USER_ID=DEINE_USER_ID
   ```

### 3️⃣ **OPENROUTER_API_KEY** (EMPFOHLEN für AI)

**So bekommst du den API Key:**
1. Gehe zu: https://openrouter.ai/
2. Erstelle einen kostenlosen Account
3. Gehe zu Settings → Keys
4. **Erstelle einen neuen Key**
5. Füge ihn in `.env` ein:
   ```
   OPENROUTER_API_KEY=sk-or-v1-DEIN_KEY_HIER
   ```

**Kosten:** Kostenfreies Kontingent verfügbar, GPT-3.5-Turbo sehr günstig (~$0.002 pro 1000 Tokens)

### 4️⃣ **CALENDAR_PROVIDER** (Erstmal Mock nutzen)

Für den Start nutzen wir den Mock-Provider:
```
CALENDAR_PROVIDER=mock
```

Später kannst du auf `google` umstellen (benötigt Google Calendar Setup).

---

## 🚀 Bot starten

Sobald du **mindestens** `TELEGRAM_BOT_TOKEN` und `ADMIN_USER_ID` eingetragen hast:

```bash
# Im Projektverzeichnis (sollte bereits aktiv sein):
source venv/bin/activate  # Falls nicht schon aktiviert
python start_ssl_fixed.py
```

**Erwartete Ausgabe:**
```
╔═══════════════════════════════════════════════╗
║          🤖  AdonisAI v0.1.0  🤖              ║
║      Persönlicher KI-Assistent                ║
╚═══════════════════════════════════════════════╝

✅ Bot läuft und wartet auf Nachrichten!
```

---

## 📱 Bot in Telegram testen

1. Suche nach deinem Bot in Telegram (Username von BotFather)
2. Sende `/start`
3. Bot sollte mit Begrüßung antworten!

**Test-Befehle:**
```
/start      → Begrüßung
/help       → Hilfe
/features   → Feature-Liste
/termine    → Mock-Termine anzeigen (4 Beispiel-Events)
/heute      → Heutige Termine
/myid       → Deine User-ID
Hallo Bot!  → AI-Antwort (wenn OpenRouter konfiguriert)
```

---

## 🔧 Minimale Konfiguration für ersten Start

**Nur diese 2 Werte sind ZWINGEND erforderlich:**
```ini
TELEGRAM_BOT_TOKEN=dein_token_hier
ADMIN_USER_ID=deine_user_id
```

**Empfohlene Basis-Konfiguration:**
```ini
TELEGRAM_BOT_TOKEN=dein_token_hier
ADMIN_USER_ID=deine_user_id
OPENROUTER_API_KEY=sk-or-v1-dein_key_hier
AI_PROVIDER=openrouter
CALENDAR_PROVIDER=mock
```

---

## ❓ Problemlösung

### Bot startet nicht
```bash
# Fehler: "TELEGRAM_BOT_TOKEN not found"
# → Prüfe .env Datei:
cat .env | grep TELEGRAM_BOT_TOKEN

# Falls leer → Token eintragen
```

### Dependencies fehlen
```bash
# Neu installieren:
source venv/bin/activate
pip install -r requirements.txt --force-reinstall
```

### Virtual Environment nicht aktiviert
```bash
# Sollte (venv) vor dem Prompt zeigen:
source venv/bin/activate
```

---

## 📂 Nächste Schritte

Nach erfolgreichem Start:

1. **Google Calendar testen** (außerhalb Firmennetzwerk)
   - OAuth Setup: siehe `docs/GOOGLE_CALENDAR_SETUP.md`
   - In `.env` ändern: `CALENDAR_PROVIDER=google`

2. **WhatsApp Integration** (optional, aktuell on hold)
   - Code in `on_hold/` Ordner

3. **Unit Tests schreiben**
   - `pytest tests/`

4. **Deployment planen**
   - Replit / Render.com / eigener Server

---

## 📞 Support

Bei Problemen:
- GitHub Issues: https://github.com/WVUSAAH-Copilot-test/AdonisAI/issues
- Dokumentation: `HANDOVER.md`

**Viel Erfolg! 🎉**
