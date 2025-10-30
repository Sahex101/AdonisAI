# 🚀 AdonisAI - Kompletter Setup Guide

**Erstellt:** 30. Oktober 2025  
**Letzter Stand:** Phase 4 - Telegram Bot läuft, WhatsApp auf Hold

---

## 📋 Teil 1: Context für GitHub Copilot

> **Kopiere diesen Text und gib ihn GitHub Copilot, wenn du am Projekt weiterarbeitest:**

```
Ich arbeite an AdonisAI, einem persönlichen KI-Assistenten mit folgenden Features:

AKTUELLER STAND (30. Oktober 2025):
- ✅ Telegram Bot AKTIV und funktionsfähig (src/bot/telegram_bot_ssl_fixed.py)
- ✅ OpenRouter AI Integration (GPT-3.5-Turbo, Claude, Mistral etc.)
- ✅ HuggingFace AI Provider als Alternative
- ✅ Google Calendar OAuth2 Integration (implementiert, braucht Test außerhalb Firmennetzwerk)
- ✅ Mock Calendar Provider für Testing (4 Beispiel-Events)
- ✅ Context Management mit persistentem Storage
- ✅ Interaction Logging für Personal AI Training
- ✅ SSL-Fix für Corporate Networks (Zscaler)
- 🔶 WhatsApp Integration auf Hold (95% fertig, in on_hold/ Ordner)

PROJEKTSTRUKTUR:
- src/bot/ - Telegram Bot (telegram_bot.py + telegram_bot_ssl_fixed.py)
- src/ai/ - AI Provider (OpenRouter + HuggingFace)
- src/calendar/ - Calendar Module (neu strukturiert)
- src/gcalendar/ - Legacy Calendar Code (wird noch benutzt)
- src/utils/ - Context Manager, NLP Utils
- src/storage/ - Persistent Storage, Interaction Logger
- on_hold/ - WhatsApp Bridge + Bot (pausiert)
- docs/setup/ - Setup Dokumentation

AKTIVE BOT-BEFEHLE:
/start, /help, /info, /features, /termine, /heute, /morgen, /woche, /next, 
/myid, /stats, /shutdown, /forget

TECHNISCHER STACK:
- Python 3.6+ (Oracle Linux 8.10 getestet)
- python-telegram-bot für Telegram
- OpenRouter API für AI (Multi-Model)
- Google Calendar API v3
- SQLite für Interaction Logging
- SSL Monkey-Patches für Corporate Networks

KONFIGURATION (.env):
- TELEGRAM_BOT_TOKEN - Bot Token von @BotFather
- ADMIN_USER_ID - Deine Telegram User-ID
- AI_PROVIDER - "openrouter" oder "huggingface"
- OPENROUTER_API_KEY - API Key von openrouter.ai
- CALENDAR_PROVIDER - "google" oder "mock"
- GOOGLE_CREDENTIALS_FILE - credentials.json Pfad
- HF_API_TOKEN - HuggingFace Token (optional)

BOT STARTEN:
python start_ssl_fixed.py  (für Corporate Networks mit Zscaler)
python start_bot.py        (für normale Netzwerke)

NÄCHSTE SCHRITTE:
1. Google Calendar OAuth außerhalb Firmennetzwerk testen
2. Calendar-Legacy Code (src/gcalendar/) vollständig migrieren zu src/calendar/
3. WhatsApp Integration reaktivieren (Context Manager API anpassen)
4. Unit Tests schreiben
5. Personal AI Model trainieren mit gesammelten Interactions

BEKANNTE ISSUES:
- Python 3.6 Cryptography Deprecation Warning (harmlos)
- WhatsApp Context Manager braucht API-Anpassung
- Calendar Imports teilweise noch auf gcalendar/ statt calendar/

Das Projekt ist produktionsreif für Telegram. WhatsApp ist pausiert bis Telegram + Calendar getestet sind.
```

---

## 💻 Teil 2: Laptop Setup (von 0 auf 100)

### Schritt 1: Betriebssystem & Basics

#### Windows 11 (empfohlen)
```powershell
# Windows Terminal installieren (aus Microsoft Store)
# Git installieren
winget install Git.Git
```

#### macOS
```bash
# Homebrew installieren
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Git kommt mit macOS
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install git curl build-essential -y
```

---

### Schritt 2: Python Installation

**Empfohlene Version:** Python 3.9 oder 3.10 (3.11+ kann Probleme mit alten Packages haben)

#### Windows
```powershell
# Python von python.org herunterladen und installieren
winget install Python.Python.3.10

# WICHTIG: "Add to PATH" ankreuzen!
```
**Link:** https://www.python.org/downloads/

#### macOS
```bash
brew install python@3.10
```

#### Linux
```bash
sudo apt install python3.10 python3.10-venv python3-pip -y
```

**Verifizieren:**
```bash
python3 --version  # Sollte 3.9 oder 3.10 zeigen
pip3 --version
```

---

### Schritt 3: VS Code Installation

**Download:** https://code.visualstudio.com/

#### Windows
```powershell
winget install Microsoft.VisualStudioCode
```

#### macOS
```bash
brew install --cask visual-studio-code
```

#### Linux
```bash
sudo snap install code --classic
```

---

### Schritt 4: VS Code Extensions

**WICHTIG:** Installiere diese Extensions in VS Code:

1. **GitHub Copilot** (ms-vscode.vscode-copilot)
   - GitHub Copilot Account nötig: https://github.com/features/copilot

2. **Python** (ms-python.python)
   - Syntax Highlighting, Linting, Debugging

3. **Pylance** (ms-python.vscode-pylance)
   - Type Checking, IntelliSense

4. **GitLens** (eamodio.gitlens)
   - Git History, Blame, Diff

5. **Python Indent** (KevinRose.vsc-python-indent)
   - Auto-Indentation

**Installation via Command Palette:**
```
Ctrl+Shift+P (Windows/Linux) oder Cmd+Shift+P (macOS)
> Extensions: Install Extensions
```

---

### Schritt 5: Git & GitHub Setup

#### SSH Key erstellen (empfohlen)
```bash
ssh-keygen -t ed25519 -C "deine.email@example.com"
# Enter drücken für Default-Pfad
# Passwort eingeben (optional)

# Public Key anzeigen
cat ~/.ssh/id_ed25519.pub
```

**Zu GitHub hinzufügen:**
1. Gehe zu: https://github.com/settings/keys
2. "New SSH Key"
3. Public Key einfügen

#### Git konfigurieren
```bash
git config --global user.name "Dein Name"
git config --global user.email "deine.email@example.com"
git config --global init.defaultBranch main
```

---

### Schritt 6: Projekt klonen

```bash
# Navigiere zu deinem Arbeitsverzeichnis
cd ~/Documents  # macOS/Linux
cd C:\Users\DeinName\Documents  # Windows

# Repository klonen (SSH)
git clone git@github.com:WVUSAAH-Copilot-test/AdonisAI.git
cd AdonisAI

# Oder HTTPS (wenn kein SSH Key)
git clone https://github.com/WVUSAAH-Copilot-test/AdonisAI.git
cd AdonisAI
```

---

### Schritt 7: Python Virtual Environment

```bash
# In Projektverzeichnis (AdonisAI/)

# Virtual Environment erstellen
python3 -m venv venv

# Aktivieren
# macOS/Linux:
source venv/bin/activate

# Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Windows (CMD):
.\venv\Scripts\activate.bat

# Pip upgraden
pip install --upgrade pip

# Dependencies installieren
pip install -r requirements.txt
```

**Hinweis:** Wenn requirements.txt fehlt oder Fehler wirft:
```bash
pip install python-telegram-bot python-dotenv openai requests google-auth google-auth-oauthlib google-api-python-client
```

---

### Schritt 8: Credentials & Config

#### 8.1 Telegram Bot Token

**Token holen:**
1. Telegram öffnen
2. Nach `@BotFather` suchen
3. `/newbot` senden
4. Namen und Username vergeben
5. **Token kopieren** (sieht aus wie: `123456789:ABCdefGHI...`)

**Deine User-ID holen:**
1. Nach `@userinfobot` suchen
2. Bot starten
3. **ID kopieren** (z.B. `6451279900`)

#### 8.2 OpenRouter API Key

**Key holen:**
1. Gehe zu: https://openrouter.ai/
2. Account erstellen (kostenlos)
3. Settings → Keys → Create Key
4. **API Key kopieren** (sieht aus wie: `sk-or-v1-...`)

**Kosten:** 
- Kostenfreies Kontingent verfügbar
- GPT-3.5-Turbo: ~$0.002 pro 1000 Tokens (sehr günstig)
- Alternative: HuggingFace (kostenlos)

#### 8.3 Google Calendar (optional)

**Credentials holen:**
1. Gehe zu: https://console.cloud.google.com/
2. Neues Projekt erstellen
3. APIs & Services → Enable APIs → Google Calendar API
4. Credentials → Create Credentials → OAuth Client ID
5. Application Type: Desktop App
6. **credentials.json herunterladen**

**Anleitung:** `docs/setup/GOOGLE_CALENDAR_QUICKSTART.md`

#### 8.4 .env Datei erstellen

```bash
# Im Projektverzeichnis (AdonisAI/)
cp .env.example .env
nano .env  # oder code .env (VS Code)
```

**Minimale .env:**
```ini
# Telegram
TELEGRAM_BOT_TOKEN=DEIN_TOKEN_HIER
ADMIN_USER_ID=DEINE_USER_ID

# AI Provider
AI_PROVIDER=openrouter
OPENROUTER_API_KEY=DEIN_API_KEY

# Calendar (erstmal Mock für Testing)
CALENDAR_PROVIDER=mock

# Optional: HuggingFace
HF_API_TOKEN=
```

---

### Schritt 9: Bot starten (Erster Test)

```bash
# Virtual Environment aktiviert? (sollte (venv) vor Prompt zeigen)
source venv/bin/activate  # falls nicht

# Bot starten
python start_ssl_fixed.py

# Sollte ausgeben:
# ✅ Bot läuft und wartet auf Nachrichten!
# 📱 Öffne Telegram und sende /start an deinen Bot
```

**In Telegram testen:**
1. Suche nach deinem Bot (Username von BotFather)
2. `/start` senden
3. Bot sollte antworten!

**Erste Befehle:**
```
/start      → Begrüßung
/help       → Hilfe
/termine    → Mock-Termine anzeigen
/myid       → Deine User-ID
Hallo Bot!  → AI-Antwort
```

---

## 🧪 Teil 3: Testing-Checkliste

### Schneller Smoke-Test (5 Minuten)

```bash
# 1. Python Version
python3 --version
# ✅ Sollte 3.9+ sein

# 2. Dependencies
pip list | grep telegram
# ✅ python-telegram-bot sollte erscheinen

# 3. Imports testen
python -c "from src.bot.telegram_bot_ssl_fixed import AdonisBot; print('✅ OK')"
# ✅ Sollte "OK" ausgeben

# 4. Config prüfen
grep TELEGRAM_BOT_TOKEN .env
# ✅ Sollte deinen Token zeigen (nicht leer)

# 5. Bot starten
python start_ssl_fixed.py
# ✅ Sollte "Bot läuft" zeigen
```

### Feature-Tests in Telegram

**Basis-Funktionen:**
- [ ] `/start` → Begrüßung erscheint
- [ ] `/help` → Hilfe-Text erscheint
- [ ] `/myid` → Deine User-ID erscheint

**Calendar:**
- [ ] `/termine` → 4 Mock-Events angezeigt
- [ ] `/heute` → Heutige Termine
- [ ] `/morgen` → Morgige Termine

**AI:**
- [ ] `Hallo!` → Bot antwortet mit KI
- [ ] `Was ist 2+2?` → Bot rechnet
- [ ] Mehrere Nachrichten → Context wird beibehalten

**Admin:**
- [ ] `/stats` → Statistiken (nur wenn ADMIN_USER_ID = deine ID)
- [ ] `/forget` → Context löschen

### Google Calendar Test (außerhalb Firmennetzwerk)

```bash
# 1. credentials.json ins Projekt kopieren
cp ~/Downloads/credentials.json .

# 2. In .env ändern
CALENDAR_PROVIDER=google

# 3. Bot starten
python start_ssl_fixed.py

# 4. In Telegram
/termine
# → OAuth-Flow sollte starten
# → Browser öffnet sich
# → Google-Login → Allow
# → token.pickle wird erstellt
```

---

## 📦 Teil 4: Backup & Migration

### Was du VOM Firmenlaptop mitnehmen musst:

#### 1. Git Repository
```bash
# Alles committen
git add .
git commit -m "Final commit from company laptop"
git push origin main

# Alle Branches pushen
git push --all
```

#### 2. Credentials sichern (NICHT in Git!)
```bash
# Diese Dateien separat sichern (USB, Cloud):
.env
credentials.json
token.pickle  # Falls Google OAuth schon läuft
data/interactions.db  # Interaction History
data/contexts/  # User Contexts
```

**WICHTIG:** ❌ NIEMALS in Git committen!

#### 3. Nützliche Logs
```bash
# Falls du Debug-Info brauchst
cp bot.log backup/
cp logs/ backup/ -r
```

---

## 🔄 Teil 5: Auf privatem Laptop wiederherstellen

```bash
# 1. Repository klonen (siehe Schritt 6 oben)
git clone git@github.com:WVUSAAH-Copilot-test/AdonisAI.git
cd AdonisAI

# 2. Credentials einfügen
# USB-Stick/Cloud: Kopiere gesicherte Dateien
cp ~/backup/.env .
cp ~/backup/credentials.json .
cp ~/backup/token.pickle .  # Falls vorhanden

# 3. Datenbank/Contexts wiederherstellen (optional)
cp -r ~/backup/data .

# 4. Virtual Environment + Dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. Bot starten
python start_ssl_fixed.py
```

---

## 🛠️ Teil 6: Troubleshooting

### Problem: Bot startet nicht

**Fehler:** `ModuleNotFoundError`
```bash
# Lösung: Dependencies neu installieren
pip install -r requirements.txt --force-reinstall
```

**Fehler:** `TELEGRAM_BOT_TOKEN not found`
```bash
# Lösung: .env prüfen
cat .env | grep TELEGRAM_BOT_TOKEN
# Falls leer → Token eintragen
```

**Fehler:** `SSL: CERTIFICATE_VERIFY_FAILED`
```bash
# Lösung: start_ssl_fixed.py nutzen statt start_bot.py
python start_ssl_fixed.py
```

### Problem: Google Calendar OAuth schlägt fehl

**Fehler:** `credentials.json not found`
```bash
# Lösung: Von Google Cloud Console herunterladen
# Siehe: docs/setup/GOOGLE_CALENDAR_QUICKSTART.md
```

**Fehler:** `Access blocked: This app isn't verified`
```bash
# Lösung: Im OAuth-Screen auf "Advanced" → "Go to App (unsafe)"
# Oder: App in Google Cloud Console verifizieren lassen
```

### Problem: Bot antwortet nicht

**Check 1:** Bot läuft?
```bash
ps aux | grep python  # Linux/macOS
tasklist | findstr python  # Windows
```

**Check 2:** Richtiger Bot?
```bash
# Prüfe Token in .env mit BotFather
# Sende /mybots zu @BotFather → Token vergleichen
```

**Check 3:** Logs prüfen
```bash
tail -f bot.log  # Falls Bot mit Logging läuft
```

---

## 📚 Teil 7: Wichtige Links & Ressourcen

### Dokumentation

| Was | Link |
|-----|------|
| **Telegram Bot API** | https://core.telegram.org/bots/api |
| **python-telegram-bot** | https://docs.python-telegram-bot.org/ |
| **OpenRouter** | https://openrouter.ai/docs |
| **Google Calendar API** | https://developers.google.com/calendar/api/quickstart/python |
| **HuggingFace** | https://huggingface.co/docs |

### Tools

| Tool | Link | Zweck |
|------|------|-------|
| **BotFather** | t.me/BotFather | Telegram Bot erstellen |
| **userinfobot** | t.me/userinfobot | Telegram User-ID holen |
| **Google Cloud Console** | https://console.cloud.google.com/ | Calendar API aktivieren |
| **OpenRouter Dashboard** | https://openrouter.ai/keys | API Keys verwalten |
| **VS Code** | https://code.visualstudio.com/ | Editor |
| **Python** | https://www.python.org/downloads/ | Python Installation |
| **Git** | https://git-scm.com/downloads | Version Control |

### Projekt-Dateien

| Datei | Zweck |
|-------|-------|
| `start_ssl_fixed.py` | Bot starten (mit SSL-Fix) |
| `start_bot.py` | Bot starten (Standard) |
| `requirements.txt` | Python Dependencies |
| `.env` | Konfiguration (NICHT committen!) |
| `PROJECT_STATUS.md` | Projekt-Übersicht |
| `docs/setup/TELEGRAM_SETUP.md` | Telegram Setup |
| `docs/setup/GOOGLE_CALENDAR_QUICKSTART.md` | Google Calendar Setup |
| `on_hold/README.md` | WhatsApp Status |

---

## 🎯 Teil 8: Nächste Schritte (Weiterentwicklung)

### Priorität 1: Testing & Stabilität
```
1. Google Calendar außerhalb Firmennetzwerk testen
   → python start_ssl_fixed.py
   → /termine in Telegram
   → OAuth durchführen

2. Unit Tests schreiben
   → tests/ Ordner nutzen
   → pytest installieren: pip install pytest
   → Tests laufen: pytest tests/

3. Error Handling verbessern
   → Try-Catch Blöcke prüfen
   → Logs detaillierter machen
```

### Priorität 2: WhatsApp reaktivieren
```
1. Context Manager API anpassen
   → on_hold/whatsapp_bot.py öffnen
   → get_or_create_context() Fehler fixen

2. WhatsApp Bridge starten
   → cd on_hold/whatsapp_bridge
   → npm install
   → node server.js
   → QR Code scannen

3. Python Bot starten
   → python -m on_hold.whatsapp_bot
```

### Priorität 3: Calendar-Migration
```
1. Legacy Code migrieren
   → src/gcalendar/ → src/calendar/
   → Alle Imports updaten

2. iCloud Provider implementieren
   → src/calendar/providers/icloud_provider.py
   → CalDAV Integration

3. Conflict Detection testen
   → check_conflicts() Methode nutzen
```

### Priorität 4: Personal AI
```
1. Interaction Data analysieren
   → data/interactions.db öffnen
   → SQLite Browser: https://sqlitebrowser.org/

2. Fine-Tuning vorbereiten
   → Daten exportieren als JSON
   → OpenAI Fine-Tuning Format

3. Custom Model trainieren
   → HuggingFace Fine-Tuning
   → Oder OpenAI Fine-Tuning API
```

---

## 🚀 Quick Start (TL;DR)

```bash
# 1. Python 3.10 installieren
# 2. VS Code + Extensions installieren
# 3. Git konfigurieren

# 4. Projekt klonen
git clone git@github.com:WVUSAAH-Copilot-test/AdonisAI.git
cd AdonisAI

# 5. Virtual Environment
python3 -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 6. .env erstellen (Telegram Token, OpenRouter Key)
cp .env.example .env
nano .env  # Tokens eintragen

# 7. Bot starten
python start_ssl_fixed.py

# 8. In Telegram testen
# → Bot suchen → /start
```

---

## ✅ Checkliste: Setup komplett?

- [ ] Python 3.9+ installiert (`python3 --version`)
- [ ] VS Code + GitHub Copilot installiert
- [ ] Git konfiguriert (`git config --list`)
- [ ] Repository geklont
- [ ] Virtual Environment erstellt & aktiviert
- [ ] Dependencies installiert (`pip list`)
- [ ] .env Datei mit Tokens erstellt
- [ ] Bot startet ohne Fehler
- [ ] `/start` in Telegram funktioniert
- [ ] `/termine` zeigt Mock-Events
- [ ] AI antwortet auf Nachrichten
- [ ] credentials.json gesichert (falls vorhanden)
- [ ] Projekt gepusht zu GitHub

**Wenn alle ✅ → Du kannst loslegen! 🎉**

---

## 📞 Support & Community

### GitHub Issues
Probleme melden: https://github.com/WVUSAAH-Copilot-test/AdonisAI/issues

### Discord/Telegram Communities
- Python Deutschland: https://t.me/pythonde
- Telegram Bot Developers: https://t.me/TelegramBots

### Stack Overflow Tags
- `python-telegram-bot`
- `google-calendar-api`
- `openai-api`

---

**Viel Erfolg mit dem Projekt! 🚀**  
*Erstellt mit ❤️ von GitHub Copilot*

**Letzte Aktualisierung:** 30. Oktober 2025
