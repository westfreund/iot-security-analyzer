"""
Configuration Manager
Verwaltet Konfigurationen und Profile für den IoT Security Analyzer
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional


class ConfigManager:
    """Verwaltet Konfigurationen und Profile"""
    
    def __init__(self, config_dir: str = "config"):
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(exist_ok=True)
        
        self.profiles_dir = self.config_dir / "profiles"
        self.profiles_dir.mkdir(exist_ok=True)
        
        # Default-Konfiguration
        self.config = self._load_default_config()
    
    def _load_default_config(self) -> Dict:
        """Lädt die Standard-Konfiguration"""
        default_path = self.config_dir / "default.json"
        
        if default_path.exists():
            with open(default_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # Fallback-Konfiguration
        return {
            "version": "1.0",
            "target": {
                "ip": None,
                "mac": None,
                "hostname": None
            },
            "threats": [],
            "scan_intensity": "standard",
            "timeout": 300,
            "parallel_scans": 5,
            "output_dir": "reports",
            "report_format": "markdown",
            "verbose": False,
            "network": {
                "interface": "auto",
                "retry_attempts": 3,
                "retry_delay": 2
            },
            "thresholds": {
                "port_scan_delay": 0.1,
                "max_connections": 100,
                "response_timeout": 5
            }
        }
    
    def set_target(self, ip: Optional[str] = None, mac: Optional[str] = None, hostname: Optional[str] = None):
        """Setzt das Zielgerät"""
        if ip:
            self.config["target"]["ip"] = ip
        if mac:
            self.config["target"]["mac"] = mac.upper()
        if hostname:
            self.config["target"]["hostname"] = hostname
    
    def set_threats(self, threats: List[str]):
        """Setzt die zu prüfenden Bedrohungen"""
        self.config["threats"] = threats
    
    def set_intensity(self, intensity: str):
        """Setzt die Scan-Intensität"""
        if intensity not in ["quick", "standard", "deep"]:
            raise ValueError(f"Ungültige Intensität: {intensity}")
        
        self.config["scan_intensity"] = intensity
        
        # Intensitäts-abhängige Parameter
        if intensity == "quick":
            self.config["timeout"] = 60
            self.config["parallel_scans"] = 10
            self.config["thresholds"]["port_scan_delay"] = 0.05
        elif intensity == "standard":
            self.config["timeout"] = 300
            self.config["parallel_scans"] = 5
            self.config["thresholds"]["port_scan_delay"] = 0.1
        elif intensity == "deep":
            self.config["timeout"] = 900
            self.config["parallel_scans"] = 2
            self.config["thresholds"]["port_scan_delay"] = 0.5
    
    def get_config(self) -> Dict:
        """Gibt die aktuelle Konfiguration zurück"""
        return self.config.copy()
    
    def save_profile(self, name: str) -> str:
        """Speichert die aktuelle Konfiguration als Profil"""
        if not name:
            raise ValueError("Profilname darf nicht leer sein")
        
        # Sanitize filename
        safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        profile_path = self.profiles_dir / f"{safe_name}.json"
        
        profile_data = self.config.copy()
        profile_data["_metadata"] = {
            "name": name,
            "created": datetime.now().isoformat(),
            "version": "1.0"
        }
        
        with open(profile_path, 'w', encoding='utf-8') as f:
            json.dump(profile_data, f, indent=2, ensure_ascii=False)
        
        return str(profile_path)
    
    def load_profile(self, path: str) -> bool:
        """Lädt ein Profil"""
        profile_path = Path(path)
        
        # Wenn nur Name angegeben, im profiles-Verzeichnis suchen
        if not profile_path.exists():
            profile_path = self.profiles_dir / path
            if not profile_path.suffix:
                profile_path = profile_path.with_suffix('.json')
        
        if not profile_path.exists():
            return False
        
        try:
            with open(profile_path, 'r', encoding='utf-8') as f:
                loaded_config = json.load(f)
            
            # Metadaten entfernen
            loaded_config.pop("_metadata", None)
            
            # Mit defaults mergen
            self.config.update(loaded_config)
            return True
        except Exception as e:
            print(f"Fehler beim Laden des Profils: {e}")
            return False
    
    def list_profiles(self) -> List[str]:
        """Listet alle verfügbaren Profile auf"""
        profiles = []
        for profile_file in self.profiles_dir.glob("*.json"):
            profiles.append(profile_file.stem)
        return sorted(profiles)
    
    def validate_config(self) -> tuple[bool, List[str]]:
        """Validiert die Konfiguration"""
        errors = []
        
        # Ziel prüfen
        target = self.config.get("target", {})
        if not any([target.get("ip"), target.get("mac"), target.get("hostname")]):
            errors.append("Kein Zielgerät definiert (IP, MAC oder Hostname erforderlich)")
        
        # IP-Adresse validieren (basic)
        if target.get("ip"):
            ip = target["ip"]
            parts = ip.split(".")
            if len(parts) != 4:
                errors.append(f"Ungültige IP-Adresse: {ip}")
            else:
                try:
                    for part in parts:
                        num = int(part)
                        if num < 0 or num > 255:
                            errors.append(f"Ungültige IP-Adresse: {ip}")
                            break
                except ValueError:
                    errors.append(f"Ungültige IP-Adresse: {ip}")
        
        # MAC-Adresse validieren (basic)
        if target.get("mac"):
            mac = target["mac"]
            if len(mac.replace(":", "")) != 12:
                errors.append(f"Ungültige MAC-Adresse: {mac}")
        
        # Bedrohungen prüfen
        if not self.config.get("threats"):
            errors.append("Keine Bedrohungen ausgewählt")
        
        return (len(errors) == 0, errors)
    
    def export_config(self, path: str):
        """Exportiert die Konfiguration"""
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def import_config(self, path: str):
        """Importiert eine Konfiguration"""
        with open(path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
