"""
Context Manager - Verwaltet Chat-Historie für KI-Kontext
"""

import json
import logging
from typing import Dict, List, Optional
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class ContextManager:
    """
    Verwaltet Chat-Kontext pro User
    Speichert die letzten N Nachrichten für Kontext-Awareness
    """
    
    def __init__(self, max_messages: int = 10, ttl_minutes: int = 30):
        """
        Args:
            max_messages: Max. Anzahl Nachrichten pro User
            ttl_minutes: Time-to-live in Minuten (alte Nachrichten werden gelöscht)
        """
        self.max_messages = max_messages
        self.ttl_minutes = ttl_minutes
        self.contexts: Dict[int, List[Dict]] = {}  # user_id -> messages
        self.restored_contexts: Dict[int, Dict] = {}  # user_id -> compressed context
    
    def add_message(self, user_id: int, role: str, content: str):
        """
        Fügt eine Nachricht zum Kontext hinzu
        
        Args:
            user_id: Telegram User ID
            role: "user" oder "assistant"
            content: Nachrichteninhalt
        """
        if user_id not in self.contexts:
            self.contexts[user_id] = []
        
        message = {
            'role': role,
            'content': content,
            'timestamp': datetime.now()
        }
        
        self.contexts[user_id].append(message)
        
        # Cleanup: Entferne alte Nachrichten
        self._cleanup_old_messages(user_id)
        
        # Limitiere auf max_messages
        if len(self.contexts[user_id]) > self.max_messages:
            self.contexts[user_id] = self.contexts[user_id][-self.max_messages:]
    
    def get_context(self, user_id: int) -> List[Dict]:
        """
        Gibt den Kontext für einen User zurück
        
        Args:
            user_id: Telegram User ID
            
        Returns:
            Liste von Messages (role, content)
        """
        if user_id not in self.contexts:
            return []
        
        self._cleanup_old_messages(user_id)
        
        # Returniere nur role und content (ohne timestamp)
        return [
            {'role': msg['role'], 'content': msg['content']}
            for msg in self.contexts[user_id]
        ]
    
    def get_context_summary(self, user_id: int) -> str:
        """
        Erstellt eine textuelle Zusammenfassung des Kontexts
        
        Args:
            user_id: Telegram User ID
            
        Returns:
            Kontext als String
        """
        messages = self.get_context(user_id)
        
        if not messages:
            return "Keine vorherige Konversation."
        
        summary = "CHAT-VERLAUF:\n"
        for msg in messages[-5:]:  # Nur letzte 5 für Summary
            role_label = "User" if msg['role'] == 'user' else "AdonisAI"
            content = msg['content']
            truncated = content[:100] + ("..." if len(content) > 100 else "")
            summary += f"{role_label}: {truncated}\n"
        
        return summary
    
    def clear_context(self, user_id: int):
        """
        Löscht den Kontext für einen User
        
        Args:
            user_id: Telegram User ID
        """
        if user_id in self.contexts:
            del self.contexts[user_id]
    
    def _cleanup_old_messages(self, user_id: int):
        """
        Entfernt Nachrichten die älter als TTL sind
        
        Args:
            user_id: Telegram User ID
        """
        if user_id not in self.contexts:
            return
        
        cutoff_time = datetime.now() - timedelta(minutes=self.ttl_minutes)
        
        self.contexts[user_id] = [
            msg for msg in self.contexts[user_id]
            if msg['timestamp'] > cutoff_time
        ]
    
    def get_active_users(self) -> List[int]:
        """
        Gibt Liste aller User-IDs mit aktivem Kontext zurück
        
        Returns:
            Liste von User-IDs
        """
        return list(self.contexts.keys())
    
    def set_restored_context(self, user_id: int, compressed_context: Dict):
        """
        Setzt wiederhergestellten (komprimierten) Kontext für User
        Wird beim Bot-Start geladen
        
        Args:
            user_id: Telegram User ID
            compressed_context: Komprimierte Context-Daten
        """
        self.restored_contexts[user_id] = compressed_context
        logger.info(f"✅ Restored context set for user {user_id}")
    
    def get_restored_context(self, user_id: int) -> Optional[Dict]:
        """
        Gibt wiederhergestellten Kontext für User zurück
        
        Args:
            user_id: Telegram User ID
            
        Returns:
            Komprimierte Context-Daten oder None
        """
        return self.restored_contexts.get(user_id)
    
    def compress_context_with_ai(self, user_id: int, ai_provider) -> Dict:
        """
        Komprimiert Kontext zu wichtigen Fakten via AI
        
        Args:
            user_id: Telegram User ID
            ai_provider: AI Provider Instanz
            
        Returns:
            Komprimierte Context-Daten als Dict
        """
        messages = self.get_context(user_id)
        
        if not messages:
            return {}
        
        try:
            # Formatiere Messages für AI
            conversation_text = self._format_messages_for_compression(messages)
            
            # AI-Prompt für Kompression
            compression_prompt = f"""Analysiere diese Konversation und extrahiere NUR die wichtigsten Fakten als JSON.

KONVERSATION:
{conversation_text}

EXTRAHIERE folgende Struktur (nur JSON, keine Erklärung):
{{
  "user_preferences": {{
    "communication_style": "formal/casual/professional",
    "preferred_meeting_days": ["Monday", "Wednesday"],
    "preferred_times": ["morning", "afternoon", "evening"],
    "timezone": "Europe/Berlin"
  }},
  "pending_tasks": [
    {{"type": "meeting", "with": "Person", "when": "next Wednesday", "time": "14:00", "status": "planned"}}
  ],
  "important_notes": [
    "User muss Schlüssel beantragen für Büro im 3. Bezirk Wien",
    "Kunde Max möchte Termin nächste Woche",
    "Andere wichtige Info die User erwähnt hat"
  ],
  "active_contacts": ["Name1", "Name2"],
  "context_facts": [
    "Wichtiger Fakt 1",
    "Wichtiger Fakt 2"
  ],
  "recent_events": [
    {{"type": "meeting_created", "with": "Person", "when": "date", "time": "time"}}
  ],
  "last_topic": "Kurze Beschreibung des letzten Themas",
  "user_info": {{
    "name": "falls erwähnt",
    "role": "falls erwähnt",
    "company": "falls erwähnt"
  }}
}}

⚠️ WICHTIG: 'important_notes' muss ALLE wichtigen User-Aussagen enthalten!
Beispiele für important_notes:
- "Ich muss XYZ beantragen/erledigen/organisieren"
- "Kunde X möchte Y"
- "Nächste Woche findet Z statt"
- "Ich brauche/suche/plane A"

Nur relevante Felder füllen. Leere Felder weglassen. NUR JSON zurückgeben!"""
            
            # AI generiert Kompression
            response = ai_provider.generate_response(
                compression_prompt,
                context="Du bist ein Context-Kompressor. Extrahiere nur wichtige Fakten."
            )
            
            # Parse JSON
            try:
                # Versuche JSON zu extrahieren (falls AI Text drumherum schreibt)
                import re
                json_match = re.search(r'\{.*\}', response, re.DOTALL)
                if json_match:
                    compressed = json.loads(json_match.group(0))
                else:
                    compressed = json.loads(response)
                
                logger.info(f"🧠 Context compressed for user {user_id}")
                return compressed
                
            except json.JSONDecodeError as e:
                logger.warning(f"⚠️ AI response not valid JSON: {e}")
                # Fallback: Speichere letzte 5 Messages raw
                return {
                    "fallback": True,
                    "raw_messages": messages[-5:],
                    "last_topic": messages[-1]['content'] if messages else "Unknown"
                }
                
        except Exception as e:
            logger.error(f"❌ Context compression failed: {e}")
            return {
                "error": str(e),
                "fallback": True,
                "raw_messages": messages[-3:] if len(messages) >= 3 else messages
            }
    
    def _format_messages_for_compression(self, messages: List[Dict]) -> str:
        """
        Formatiert Messages für AI-Compression
        
        Args:
            messages: Liste von Messages
            
        Returns:
            Formatierter Text
        """
        formatted = []
        for i, msg in enumerate(messages, 1):
            role = "User" if msg['role'] == 'user' else "AdonisAI"
            formatted.append(f"{i}. {role}: {msg['content']}")
        
        return "\n".join(formatted)

