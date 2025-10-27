"""
Persistent Context Store
Speichert komprimierten Kontext als JSON-Dateien für Bot-Restarts
"""

import json
import logging
from pathlib import Path
from typing import Optional, Dict, List
from datetime import datetime

logger = logging.getLogger(__name__)


class PersistentContextStore:
    """
    Speichert komprimierte User-Kontexte als JSON-Dateien
    
    Vorteile:
    - Bot-Restarts: Kontext bleibt erhalten
    - Token-Optimierung: Nur wichtige Fakten statt alle Messages
    - Privacy: User kann Kontext löschen (/forget)
    - Backup: Automatische Versionierung
    """
    
    def __init__(self, storage_path: str = "data/contexts/"):
        """
        Initialisiert den Context Store
        
        Args:
            storage_path: Verzeichnis für JSON-Dateien
        """
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)
        logger.info(f"✅ PersistentContextStore initialisiert: {self.storage_path}")
    
    def save_compressed_context(
        self, 
        user_id: int, 
        compressed_data: Dict
    ) -> bool:
        """
        Speichert komprimierten Kontext für einen User
        
        Args:
            user_id: Telegram User ID
            compressed_data: Komprimierte Context-Daten (von AI generiert)
            
        Returns:
            True wenn erfolgreich gespeichert
        """
        try:
            file_path = self._get_context_file(user_id)
            
            # Vollständiges Daten-Objekt
            data = {
                "user_id": user_id,
                "version": "1.0",
                "created_at": datetime.now().isoformat(),
                "last_updated": datetime.now().isoformat(),
                "compressed_context": compressed_data
            }
            
            # Backup erstellen falls File existiert
            if file_path.exists():
                self._create_backup(file_path)
            
            # Speichern als JSON
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"💾 Context saved for user {user_id}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to save context for user {user_id}: {e}")
            return False
    
    def load_compressed_context(self, user_id: int) -> Optional[Dict]:
        """
        Lädt komprimierten Kontext für einen User
        
        Args:
            user_id: Telegram User ID
            
        Returns:
            Komprimierte Context-Daten oder None wenn nicht vorhanden
        """
        try:
            file_path = self._get_context_file(user_id)
            
            if not file_path.exists():
                logger.debug(f"No context file for user {user_id}")
                return None
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            logger.info(f"📥 Context loaded for user {user_id}")
            return data.get('compressed_context')
            
        except Exception as e:
            logger.error(f"❌ Failed to load context for user {user_id}: {e}")
            return None
    
    def delete_context(self, user_id: int) -> bool:
        """
        Löscht Kontext für einen User (z.B. auf /forget Command)
        
        Args:
            user_id: Telegram User ID
            
        Returns:
            True wenn erfolgreich gelöscht
        """
        try:
            file_path = self._get_context_file(user_id)
            
            if not file_path.exists():
                logger.warning(f"No context to delete for user {user_id}")
                return False
            
            # Backup erstellen vor Löschung
            self._create_backup(file_path, prefix="deleted_")
            
            # Löschen
            file_path.unlink()
            
            logger.info(f"🗑️ Context deleted for user {user_id}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to delete context for user {user_id}: {e}")
            return False
    
    def list_all_contexts(self) -> List[int]:
        """
        Listet alle User-IDs mit gespeichertem Kontext
        
        Returns:
            Liste von User-IDs
        """
        user_ids = []
        
        for file_path in self.storage_path.glob("user_*_context.json"):
            try:
                # Extrahiere User-ID aus Filename: user_123456_context.json
                user_id = int(file_path.stem.split('_')[1])
                user_ids.append(user_id)
            except (IndexError, ValueError):
                logger.warning(f"Invalid context file: {file_path}")
        
        return user_ids
    
    def get_context_info(self, user_id: int) -> Optional[Dict]:
        """
        Gibt Metadaten über gespeicherten Kontext zurück
        
        Args:
            user_id: Telegram User ID
            
        Returns:
            Dict mit Metadaten oder None
        """
        try:
            file_path = self._get_context_file(user_id)
            
            if not file_path.exists():
                return None
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Nur Metadaten, nicht den ganzen Kontext
            return {
                "user_id": data.get("user_id"),
                "version": data.get("version"),
                "created_at": data.get("created_at"),
                "last_updated": data.get("last_updated"),
                "has_preferences": "user_preferences" in data.get("compressed_context", {}),
                "has_facts": bool(data.get("compressed_context", {}).get("context_facts", [])),
                "fact_count": len(data.get("compressed_context", {}).get("context_facts", [])),
                "file_size": file_path.stat().st_size
            }
            
        except Exception as e:
            logger.error(f"Failed to get context info for user {user_id}: {e}")
            return None
    
    def cleanup_old_contexts(self, days: int = 30) -> int:
        """
        Löscht Kontexte die älter als X Tage sind
        
        Args:
            days: Maximales Alter in Tagen
            
        Returns:
            Anzahl gelöschter Kontexte
        """
        deleted_count = 0
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        
        for file_path in self.storage_path.glob("user_*_context.json"):
            try:
                # Prüfe Datei-Alter
                if file_path.stat().st_mtime < cutoff_date:
                    user_id = int(file_path.stem.split('_')[1])
                    if self.delete_context(user_id):
                        deleted_count += 1
            except Exception as e:
                logger.warning(f"Failed to cleanup {file_path}: {e}")
        
        if deleted_count > 0:
            logger.info(f"🧹 Cleaned up {deleted_count} old contexts (>{days} days)")
        
        return deleted_count
    
    def _get_context_file(self, user_id: int) -> Path:
        """
        Gibt Pfad zur Context-Datei für User zurück
        
        Args:
            user_id: Telegram User ID
            
        Returns:
            Path zur JSON-Datei
        """
        return self.storage_path / f"user_{user_id}_context.json"
    
    def _create_backup(self, file_path: Path, prefix: str = "backup_"):
        """
        Erstellt Backup einer Context-Datei
        
        Args:
            file_path: Pfad zur Original-Datei
            prefix: Prefix für Backup-Datei
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"{prefix}{file_path.stem}_{timestamp}.json"
            backup_path = self.storage_path / "backups" / backup_name
            
            # Backup-Verzeichnis erstellen
            backup_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Kopieren
            import shutil
            shutil.copy2(file_path, backup_path)
            
            logger.debug(f"📦 Backup created: {backup_name}")
            
        except Exception as e:
            logger.warning(f"Failed to create backup: {e}")
