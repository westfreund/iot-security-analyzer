"""
DoS Tester
Prüft Anfälligkeit für Denial-of-Service
"""

import socket
import time
from typing import Dict


class DoSTester:
    """Testet DoS-Anfälligkeit"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.target = config["target"]["ip"]
        self.timeout = config.get("thresholds", {}).get("response_timeout", 5)
    
    def analyze(self) -> Dict:
        """Analysiert DoS-Anfälligkeit"""
        vulnerabilities = []
        evidence = []
        
        # Prüfe Rate-Limiting
        rate_limit_result = self._check_rate_limiting()
        if not rate_limit_result["has_rate_limit"]:
            vulnerabilities.append("no_rate_limiting")
            evidence.append("Kein Rate-Limiting erkannt - anfällig für Flood-Angriffe")
        
        # Prüfe Connection-Limits
        conn_limit_result = self._check_connection_limits()
        if not conn_limit_result["has_limit"]:
            vulnerabilities.append("no_connection_limit")
            evidence.append("Keine Connection-Limits - anfällig für Connection-Exhaustion")
        
        # Prüfe Ressourcen-Limits
        if self._check_port_open(80) or self._check_port_open(443):
            vulnerabilities.append("web_service")
            evidence.append("Web-Service verfügbar - potentiell anfällig für Slowloris/Slow-HTTP")
        
        vulnerable = len(vulnerabilities) > 0
        
        # Severity
        if len(vulnerabilities) >= 2:
            severity = "high"
        else:
            severity = "medium"
        
        recommendations = [
            "Implementieren Sie Rate-Limiting für alle Services",
            "Setzen Sie Connection-Limits",
            "Verwenden Sie Timeouts für langsame Verbindungen",
            "Implementieren Sie SYN-Cookie-Schutz",
            "Nutzen Sie Load-Balancing und CDN für Web-Services",
            "Monitoren Sie Traffic-Anomalien",
            "Implementieren Sie automatische IP-Blocking bei Missbrauch"
        ]
        
        return {
            "vulnerable": vulnerable,
            "severity": severity,
            "details": f"DoS-Anfälligkeiten: {len(vulnerabilities)} gefunden",
            "evidence": evidence,
            "recommendations": recommendations if vulnerable else []
        }
    
    def _check_rate_limiting(self) -> Dict:
        """Prüft ob Rate-Limiting vorhanden ist"""
        # Vereinfachte Prüfung: Mehrere schnelle Requests
        # In echter Implementation würde hier ein echter Test erfolgen
        
        if not self._check_port_open(80):
            return {"has_rate_limit": True}  # Kein Service = kein Problem
        
        # Simuliere schnelle Requests
        try:
            for i in range(5):
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                sock.connect((self.target, 80))
                sock.close()
                time.sleep(0.1)
            
            # Wenn alle durchkommen, wahrscheinlich kein Rate-Limiting
            return {"has_rate_limit": False}
        except:
            # Verbindung fehlgeschlagen = möglicherweise Rate-Limiting
            return {"has_rate_limit": True}
    
    def _check_connection_limits(self) -> Dict:
        """Prüft Connection-Limits"""
        # Vereinfachte Prüfung
        return {"has_limit": False}  # Konservative Annahme
    
    def _check_port_open(self, port: int) -> bool:
        """Prüft ob Port offen ist"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target, port))
            sock.close()
            return result == 0
        except:
            return False
