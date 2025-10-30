#!/bin/bash
# Pre-Commit Check - Führe vor jedem Git Commit aus

echo "🔍 Pre-Commit Checks werden ausgeführt..."

ERRORS=0

# 1. Python Syntax Check
echo ""
echo "📌 Check 1: Python Syntax"
python3 -m py_compile src/**/*.py 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ Keine Syntax-Fehler"
else
    echo "❌ Syntax-Fehler gefunden!"
    ERRORS=$((ERRORS + 1))
fi

# 2. Import Check
echo ""
echo "📌 Check 2: Imports"
python3 -c "from src.bot.telegram_bot_ssl_fixed import AdonisBot" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ Imports funktionieren"
else
    echo "❌ Import-Fehler!"
    ERRORS=$((ERRORS + 1))
fi

# 3. .env Check (darf nicht committed werden)
echo ""
echo "📌 Check 3: Sensitive Files"
if git diff --cached --name-only | grep -E "^\.env$|token\.pickle|credentials\.json"; then
    echo "❌ ACHTUNG: Sensitive Files werden committed!"
    echo "   → .env, token.pickle, credentials.json NICHT committen!"
    ERRORS=$((ERRORS + 1))
else
    echo "✅ Keine sensitiven Dateien"
fi

# 4. Large Files Check
echo ""
echo "📌 Check 4: File Size"
LARGE_FILES=$(git diff --cached --name-only | xargs -I {} du -sh {} 2>/dev/null | awk '$1 ~ /M$/ {print}')
if [ ! -z "$LARGE_FILES" ]; then
    echo "⚠️  Große Dateien gefunden:"
    echo "$LARGE_FILES"
    echo "   Überlege ob diese wirklich committed werden sollen"
else
    echo "✅ Keine großen Dateien"
fi

# 5. TODO/FIXME Check
echo ""
echo "📌 Check 5: TODOs"
TODO_COUNT=$(git diff --cached | grep -E "TODO|FIXME" | wc -l)
if [ $TODO_COUNT -gt 0 ]; then
    echo "ℹ️  $TODO_COUNT neue TODOs/FIXMEs gefunden"
    git diff --cached | grep -E "TODO|FIXME" | head -5
fi

# Zusammenfassung
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [ $ERRORS -eq 0 ]; then
    echo "✅ Alle Checks bestanden!"
    echo "   Du kannst jetzt committen: git commit -m '...'"
    exit 0
else
    echo "❌ $ERRORS Check(s) fehlgeschlagen!"
    echo "   Bitte Fehler beheben vor dem Commit"
    exit 1
fi
