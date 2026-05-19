"""
NLP Utilities - Hilfsfunktionen für Natural Language Processing
"""

import logging
import re
from typing import Dict, Any, Optional, List, Tuple
from datetime import datetime, timedelta
import dateparser

logger = logging.getLogger(__name__)


def parse_date(text: str, timezone: str = 'Europe/Berlin') -> Optional[datetime]:
    """
    Parst natürlichsprachliche Datums-/Zeitangaben
    
    Args:
        text: Text mit Datums-/Zeitangabe (z.B. "morgen um 15 Uhr")
        timezone: Zeitzone
        
    Returns:
        Datetime Objekt oder None
    
    Examples:
        >>> parse_date("morgen 15 Uhr")
        >>> parse_date("nächsten Montag um 10:00")
        >>> parse_date("in 2 Stunden")
    """
    parsed_date = dateparser.parse(
        text,
        settings={
            'TIMEZONE': timezone,
            'RETURN_AS_TIMEZONE_AWARE': False,
            'PREFER_DATES_FROM': 'future',
            'RELATIVE_BASE': datetime.now()
        },
        languages=['de', 'en']
    )
    
    if parsed_date:
        logger.info(f"Datum geparst: '{text}' -> {parsed_date}")
    else:
        logger.warning(f"Konnte Datum nicht parsen: '{text}'")
    
    return parsed_date


def parse_event_from_text(text: str) -> Dict[str, Any]:
    """
    Extrahiert Event-Informationen aus natürlichsprachlichem Text
    
    Args:
        text: Benutzer-Eingabe (z.B. "Erstelle Termin morgen 15 Uhr Meeting mit Team")
        
    Returns:
        Dictionary mit Event-Daten: {
            'title': str,
            'start': datetime,
            'end': datetime,
            'duration_minutes': int,
            'location': str,
            'description': str,
            'raw_text': str
        }
    
    Examples:
        >>> parse_event_from_text("Meeting morgen 15 Uhr 1 Stunde")
        >>> parse_event_from_text("Arzttermin übermorgen 10:00 in der Klinik")
    """
    result = {
        'title': None,
        'start': None,
        'end': None,
        'duration_minutes': 60,  # Default: 1 Stunde
        'location': None,
        'description': None,
        'raw_text': text
    }
    
    # 1. Zeit/Datum extrahieren
    time_info = extract_datetime_from_text(text)
    if time_info:
        result['start'] = time_info['start']
        result['duration_minutes'] = time_info['duration_minutes']
        if time_info['end']:
            result['end'] = time_info['end']
        else:
            result['end'] = result['start'] + timedelta(minutes=result['duration_minutes'])
    
    # 2. Ort extrahieren
    location = extract_location_from_text(text)
    if location:
        result['location'] = location
    
    # 3. Titel extrahieren
    title = extract_event_title(text)
    if title:
        result['title'] = title
    else:
        # Fallback: Erste paar Wörter
        words = text.split()[:5]
        result['title'] = ' '.join(words)
    
    logger.info(f"Event geparst: {result['title']} @ {result['start']}")
    
    return result


def extract_datetime_from_text(text: str) -> Optional[Dict[str, Any]]:
    """
    Extrahiert Datum, Uhrzeit und Dauer aus Text
    
    Returns:
        {
            'start': datetime,
            'end': datetime or None,
            'duration_minutes': int
        }
    """
    # Relative Zeitangaben (heute, morgen, übermorgen)
    now = datetime.now()
    relative_dates = {
        'heute': now.replace(hour=0, minute=0, second=0, microsecond=0),
        'morgen': now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1),
        'übermorgen': now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=2),
    }
    
    base_date = None
    for key, value in relative_dates.items():
        if key in text.lower():
            base_date = value
            break
    
    # Wenn keine relative Angabe, versuche Wochentag
    if not base_date:
        weekdays = {
            'montag': 0, 'dienstag': 1, 'mittwoch': 2, 'donnerstag': 3,
            'freitag': 4, 'samstag': 5, 'sonntag': 6
        }
        for day_name, day_num in weekdays.items():
            if day_name in text.lower():
                days_ahead = (day_num - now.weekday()) % 7
                if days_ahead == 0:
                    days_ahead = 7  # Nächste Woche
                base_date = now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=days_ahead)
                break
    
    # Default: heute
    if not base_date:
        base_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
    
    # Uhrzeit extrahieren (z.B. "15 Uhr", "15:30", "10.00")
    time_patterns = [
        r'(\d{1,2}):(\d{2})\s*(?:uhr)?',  # 15:30 Uhr
        r'(\d{1,2})\.(\d{2})\s*(?:uhr)?',  # 15.30 Uhr
        r'(\d{1,2})\s*uhr',                # 15 Uhr
        r'um\s*(\d{1,2}):?(\d{2})?',       # um 15:30
    ]
    
    hour = 9  # Default
    minute = 0
    
    for pattern in time_patterns:
        match = re.search(pattern, text.lower())
        if match:
            hour = int(match.group(1))
            minute = int(match.group(2)) if match.lastindex >= 2 and match.group(2) else 0
            break
    
    start_time = base_date.replace(hour=hour, minute=minute)
    
    # Dauer extrahieren (z.B. "1 Stunde", "30 Minuten", "2h")
    duration_minutes = 60  # Default
    
    duration_patterns = [
        (r'(\d+)\s*stunde[n]?', 60),      # 2 Stunden
        (r'(\d+)\s*h\b', 60),              # 2h
        (r'(\d+)\s*minute[n]?', 1),       # 30 Minuten
        (r'(\d+)\s*min\b', 1),             # 30min
    ]
    
    for pattern, multiplier in duration_patterns:
        match = re.search(pattern, text.lower())
        if match:
            duration_minutes = int(match.group(1)) * multiplier
            break
    
    end_time = start_time + timedelta(minutes=duration_minutes)
    
    return {
        'start': start_time,
        'end': end_time,
        'duration_minutes': duration_minutes
    }


def extract_location_from_text(text: str) -> Optional[str]:
    """
    Extrahiert Ort/Location aus Text
    
    Examples:
        "Meeting in Room 302"
        "Termin bei der Bank"
        "Arztbesuch in der Klinik"
    """
    location_patterns = [
        r'(?:in|im|bei)\s+(?:der\s+)?(.+?)(?:\s+um|\s+am|\s+morgen|$)',
        r'(?:@|bei)\s*([^\s]+)',
        r'location:\s*(.+?)(?:\s|$)',
    ]
    
    for pattern in location_patterns:
        match = re.search(pattern, text.lower())
        if match:
            location = match.group(1).strip()
            # Bereinige häufige Füllwörter
            location = re.sub(r'\s*(um|am|morgen|heute|termin|meeting).*$', '', location)
            if len(location) > 2:
                logger.info(f"Ort extrahiert: '{location}'")
                return location
    
    return None


def extract_event_title(text: str) -> Optional[str]:
    """
    Extrahiert Event-Titel aus Text
    
    Filtert Command-Keywords und Zeit/Ort-Angaben raus
    """
    import re
    
    # Pattern für typische Command-Strukturen
    # "Trage für morgen 15 Uhr ein Termin mit Max ein"
    # → Entferne "Trage...ein" und "für morgen 15 Uhr", behalte "Termin mit Max"
    
    text_lower = text.lower()
    
    # Entferne Präfixe wie "erstelle", "trage...ein", "mach"
    prefix_patterns = [
        r'^(erstelle|create|neuer?|mach|plane?|einplanen|trage?)\s+',
        r'^(trage|füge)\s+(ein|hinzu)\s+',
    ]
    for pattern in prefix_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)
    
    # Entferne "für [Zeit]" oder "[Zeit]" Pattern
    time_patterns = [
        r'\b(für|am|auf)\s+(heute|morgen|übermorgen|montag|dienstag|mittwoch|donnerstag|freitag|samstag|sonntag)\b',
        r'\b(heute|morgen|übermorgen)\b',
        r'\b\d{1,2}[:\.]\d{2}\s*(uhr)?\b',
        r'\bum\s+\d{1,2}[:\.]\d{2}\b',
        r'\bum\s+\d{1,2}\s+(uhr)?\b',
        r'\b(in|bei|im)\s+\d+\s+(stunden?|minuten?|min|std)\b',
    ]
    for pattern in time_patterns:
        text = re.sub(pattern, ' ', text, flags=re.IGNORECASE)
    
    # Entferne trailing "ein" (von "trage...ein")
    text = re.sub(r'\s+ein\s*$', '', text, flags=re.IGNORECASE)
    
    # Bereinige und normalisiere Leerzeichen
    text = ' '.join(text.split())
    text = text.strip()
    
    # Wenn Text mit "Termin" oder "Meeting" startet, behalte es
    # Entferne nur führende Artikel
    text = re.sub(r'^(ein|eine|der|die|das)\s+', '', text, flags=re.IGNORECASE)
    
    # Begrenze auf max 8 Wörter
    words = text.split()
    if len(words) > 8:
        text = ' '.join(words[:8])
    
    if text and len(text) > 2:
        logger.info(f"Titel extrahiert: '{text}' (Original: '{text_lower[:50]}')")
        return text
    
    return None


def extract_keywords(text: str) -> list:
    """
    Extrahiert wichtige Keywords aus Text
    
    Args:
        text: Eingabetext
        
    Returns:
        Liste von Keywords
    """
    # TODO: Implementierung mit NLP-Bibliothek in Phase 2
    # Einfache Implementierung als Platzhalter
    words = text.lower().split()
    
    # Stopwörter filtern (vereinfacht)
    stopwords = {'der', 'die', 'das', 'ein', 'eine', 'und', 'oder', 'ist', 'sind'}
    keywords = [word for word in words if word not in stopwords and len(word) > 3]
    
    return keywords


def detect_command_type(text: str) -> str:
    """
    Erkennt den Typ eines Befehls anhand von Kontext und Verben, nicht nur Keywords.

    Returns:
        Befehlstyp: 'create_event' | 'list_events' | 'delete_event' |
                    'reminder' | 'question' | 'general'
    """
    text_lower = text.lower().strip()

    # --- Kalender: ERSTELLEN (Verb + Objekt nötig) ---
    create_verbs = [
        'erstell', 'trage', 'füge', 'plan', 'mach', 'setze', 'buche',
        'create', 'add', 'schedule', 'book', 'neu', 'neue', 'neuer', 'neues'
    ]
    create_objects = [
        'termin', 'meeting', 'treffen', 'besprechung', 'appointment',
        'event', 'erinnerung', 'verabredung'
    ]
    has_create_verb = any(v in text_lower for v in create_verbs)
    has_create_obj = any(o in text_lower for o in create_objects)
    if has_create_verb and has_create_obj:
        return 'create_event'

    # --- Kalender: ANZEIGEN (Abfrage-Verben + explizites Kalender-Objekt) ---
    list_patterns = [
        r'\b(was|zeig|zeige|welche|liste|hab ich|habe ich|stehen|gibt es)\b.*(termin|meeting|kalender|verabredung|besprechung)',
        r'(termin|meeting|kalender).*(heute|morgen|übermorgen|woche|nächste)',
        r'\b(was steht|was hab ich|was habe ich)\b',
    ]
    for pattern in list_patterns:
        if re.search(pattern, text_lower):
            return 'list_events'

    # --- Kalender: LÖSCHEN ---
    delete_verbs = ['lösch', 'entfern', 'cancel', 'absag', 'streiche', 'delete', 'remove']
    delete_objects = ['termin', 'meeting', 'treffen', 'appointment', 'event']
    has_delete_verb = any(v in text_lower for v in delete_verbs)
    has_delete_obj = any(o in text_lower for o in delete_objects)
    if has_delete_verb and has_delete_obj:
        return 'delete_event'

    # --- Erinnerung ---
    reminder_keywords = ['erinner', 'remind', 'vergiss nicht', 'nicht vergessen']
    if any(kw in text_lower for kw in reminder_keywords):
        return 'reminder'

    # --- Frage (kontextuelle Prüfung — kein blindes Keyword-Matching) ---
    question_starters = ['wie ', 'was ', 'wann ', 'wo ', 'wer ', 'warum ', 'wieso ',
                         'how ', 'what ', 'when ', 'where ', 'who ', 'why ']
    if any(text_lower.startswith(s) for s in question_starters) or text_lower.endswith('?'):
        return 'question'

    return 'general'


def clean_text(text: str) -> str:
    """
    Bereinigt Text von überflüssigen Zeichen
    
    Args:
        text: Eingabetext
        
    Returns:
        Bereinigter Text
    """
    # Mehrfache Leerzeichen entfernen
    cleaned = ' '.join(text.split())
    
    # Trim
    cleaned = cleaned.strip()
    
    return cleaned
