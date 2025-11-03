# 📅 Google Calendar Integration Setup

**Stand:** 3. November 2025  
**Voraussetzung:** Du bist NICHT im Firmennetzwerk (OAuth wird blockiert)

---

## Schritt 1: Google Cloud Project erstellen

1. **Gehe zu:** https://console.cloud.google.com/
2. **Logge dich ein** mit deinem Google Account
3. **Erstelle neues Projekt:**
   - Klicke oben auf "Projekt auswählen"
   - "NEUES PROJEKT"
   - Name: `AdonisAI` (oder beliebig)
   - Klicke "Erstellen"

---

## Schritt 2: Google Calendar API aktivieren

1. **Im Dashboard:**
   - Stelle sicher, dass dein Projekt ausgewählt ist (oben links)
   
2. **Gehe zu:** "APIs & Dienste" → "Bibliothek"
   - Oder direkt: https://console.cloud.google.com/apis/library

3. **Suche:** "Google Calendar API"
   
4. **Klicke auf:** "Google Calendar API"

5. **Klicke:** "Aktivieren"

---

## Schritt 3: OAuth 2.0 Credentials erstellen

1. **Gehe zu:** "APIs & Dienste" → "Anmeldedaten"
   - Oder: https://console.cloud.google.com/apis/credentials

2. **Klicke:** "Anmeldedaten erstellen" → "OAuth-Client-ID"

3. **OAuth-Zustimmungsbildschirm konfigurieren** (falls nötig):
   - Nutzertyp: **"Extern"** auswählen
   - Klicke "Erstellen"
   
   **App-Informationen:**
   - App-Name: `AdonisAI`
   - Nutzer-Support-E-Mail: Deine E-Mail
   - Entwickler-Kontaktdaten: Deine E-Mail
   - Klicke "Speichern und fortfahren"
   
   **Bereiche:**
   - Klicke "Bereiche hinzufügen"
   - Suche: "Google Calendar API"
   - Wähle: `.../auth/calendar` (Vollzugriff)
   - Klicke "Aktualisieren"
   - Klicke "Speichern und fortfahren"
   
   **Testnutzer:**
   - Klicke "+ ADD USERS"
   - Füge deine E-Mail-Adresse hinzu
   - Klicke "Speichern und fortfahren"
   - Klicke "Zurück zum Dashboard"

4. **Zurück zu Anmeldedaten:**
   - "Anmeldedaten erstellen" → "OAuth-Client-ID"
   
5. **Anwendungstyp:**
   - Wähle: **"Desktop-App"** (wichtig!)
   - Name: `AdonisAI Desktop Client`
   - Klicke "Erstellen"

6. **Client-ID erstellt!**
   - Ein Popup erscheint mit Client-ID und Client-Secret
   - Klicke: **"JSON herunterladen"**
   - Speichere die Datei als `credentials.json`

---

## Schritt 4: credentials.json ins Projekt kopieren

```bash
# Wechsle ins Projektverzeichnis
cd /home/sahex90/Work/AdonisAI/AdonisAI

# Kopiere credentials.json von Downloads (passe Pfad an!)
cp ~/Downloads/credentials.json .

# Oder öffne Dateimanager und kopiere manuell
```

**Prüfe:**
```bash
ls -la credentials.json
# Sollte die Datei anzeigen
```

---

## Schritt 5: .env konfigurieren

Öffne `.env` und ändere:

```ini
# Von:
CALENDAR_PROVIDER=mock

# Zu:
CALENDAR_PROVIDER=google
```

Optional (credentials.json Pfad anpassen falls woanders):
```ini
GOOGLE_CREDENTIALS_FILE=./credentials.json
```

---

## Schritt 6: Bot starten und OAuth durchführen

```bash
# Bot starten
cd /home/sahex90/Work/AdonisAI/AdonisAI
source venv/bin/activate
python3 start_ssl_fixed.py
```

**In Telegram:**
```
/termine
```

**Was passiert:**
1. Bot sendet Link: "Bitte autorisiere den Zugriff auf Google Calendar"
2. Klicke auf den Link
3. Browser öffnet sich
4. Wähle deinen Google Account
5. **WICHTIG:** Wenn "Diese App wurde nicht verifiziert" erscheint:
   - Klicke "Erweitert" (Advanced)
   - Klicke "Go to AdonisAI (unsafe)" - ist OK, das ist deine eigene App!
6. Klicke "Zulassen" / "Allow"
7. Browser zeigt: "The authentication flow has completed."
8. Zurück zu Telegram → Bot zeigt deine echten Termine!

**token.pickle wird erstellt:**
- Beim ersten Mal: OAuth Flow
- Danach: Automatische Anmeldung (token.pickle wird genutzt)

---

## Schritt 7: Testen

**In Telegram:**
```
/termine         → Alle Termine
/heute           → Heutige Termine
/morgen          → Morgige Termine
/woche           → Wochenübersicht
/next            → Nächster Termin

Erstelle Termin morgen 14 Uhr "Meeting mit Max"
```

---

## 🔧 Problemlösung

### Problem: "credentials.json not found"

**Lösung:**
```bash
# Prüfe Pfad
ls -la credentials.json

# Falls woanders:
cp /pfad/zu/credentials.json /home/sahex90/Work/AdonisAI/AdonisAI/
```

### Problem: OAuth-Screen zeigt "App blockiert"

**Lösung:**
- Stelle sicher, dass du als Testnutzer hinzugefügt bist
- Gehe zu: https://console.cloud.google.com/apis/credentials/consent
- Prüfe "Testnutzer" Liste

### Problem: "Access blocked: This app isn't verified"

**Das ist normal!** Klicke:
1. "Advanced" (Erweitert)
2. "Go to AdonisAI (unsafe)"
3. Das ist sicher - es ist deine eigene App!

### Problem: Im Firmennetzwerk - OAuth schlägt fehl

**Lösung:**
- Google Calendar OAuth funktioniert NICHT hinter Corporate Firewall/Zscaler
- Nutze Mock Provider: `CALENDAR_PROVIDER=mock`
- OAuth außerhalb Firmennetzwerk durchführen (zu Hause)

---

## 📋 Schnell-Checkliste

- [ ] Google Cloud Project erstellt
- [ ] Google Calendar API aktiviert
- [ ] OAuth 2.0 Credentials erstellt (Desktop-App!)
- [ ] credentials.json heruntergeladen
- [ ] credentials.json ins Projektverzeichnis kopiert
- [ ] `.env`: `CALENDAR_PROVIDER=google`
- [ ] Bot gestartet
- [ ] `/termine` in Telegram → OAuth Flow durchgeführt
- [ ] token.pickle wurde erstellt
- [ ] Echte Termine werden angezeigt!

---

## 🎉 Fertig!

Nach erfolgreichem Setup:
- ✅ Bot liest deine echten Google Calendar Termine
- ✅ Bot kann neue Termine erstellen
- ✅ Bot erkennt Konflikte
- ✅ Natürlichsprachliche Eingabe: "Termin morgen 15 Uhr"

**Viel Erfolg! 🚀**
