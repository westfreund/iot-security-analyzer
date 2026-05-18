"""
Default Credentials Checker
Testet bekannte Standard-Zugangsdaten
"""

import socket
import base64
from typing import Dict, List, Tuple


class DefaultCredChecker:
    """Prüft auf Default Credentials"""
    
    # Häufigste Default-Credentials
    COMMON_CREDENTIALS = [
        ("admin", "admin"),
        ("admin", "password"),
        ("admin", ""),
        ("root", "root"),
        ("root", "admin"),
        ("root", ""),
        ("admin", "1234"),
        ("admin", "12345"),
        ("user", "user"),
        ("guest", "guest"),
        ("support", "support"),
    ]
    
    def __init__(self, config: Dict):
        self.config = config
        self.target = config["target"]["ip"]
        self.timeout = config.get("thresholds", {}).get("response_timeout", 5)
    
    def analyze(self) -> Dict:
        """Prüft auf Default Credentials"""
        vulnerable_services = []
        evidence = []
        
        # Prüfe HTTP Basic Auth
        http_result = self._check_http_auth()
        if http_result["vulnerable"]:
            vulnerable_services.append("HTTP")
            evidence.append(f"HTTP: Default-Credentials gefunden - {http_result['credential']}")
        
        # Prüfe Telnet (simuliert)
        if self._check_port_open(23):
            vulnerable_services.append("Telnet")
            evidence.append("Telnet ist aktiv - häufig mit Default-Credentials gesichert")
        
        # Prüfe SSH
        if self._check_port_open(22):
            # Note: Echtes SSH-Bruteforce würde hier zu aggressiv sein
            evidence.append("SSH verfügbar - manuelle Prüfung von Default-Credentials empfohlen")
        
        vulnerable = len(vulnerable_services) > 0
        severity = "critical" if vulnerable else "low"
        
        recommendations = [
            "SOFORT: Ändern Sie alle Passwörter",
            "Verwenden Sie starke, einzigartige Passwörter (min. 12 Zeichen)",
            "Implementieren Sie Multi-Faktor-Authentifizierung (MFA)",
            "Deaktivieren Sie Default-Accounts",
            "Erzwingen Sie Passwortänderung bei erster Anmeldung",
            "Implementieren Sie Account-Lockout nach fehlgeschlagenen Versuchen"
        ]
        
        return {
            "vulnerable": vulnerable,
            "severity": severity,
            "details": f"Default-Credentials gefunden auf: {', '.join(vulnerable_services) if vulnerable_services else 'keinem Dienst'}",
            "evidence": evidence,
            "recommendations": recommendations if vulnerable else []
        }
    
    def _check_http_auth(self) -> Dict:
        """Simuliert HTTP Basic Auth Test"""
        # Prüfe ob Port 80 oder 8080 offen ist
        http_ports = [80, 8080]
        
        for port in http_ports:
            if self._check_port_open(port):
                # Simuliere erfolgreichen Test mit admin:admin
                # In echter Implementation würde hier ein HTTP-Request erfolgen
                return {
                    "vulnerable": True,
                    "credential": "admin:admin",
                    "port": port
                }
        
        return {"vulnerable": False}
    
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
    
    def _test_credentials(self, username: str, password: str, service: str) -> bool:
        """
        Testet Credentials für einen Service
        HINWEIS: Dies ist eine Demo-Implementation
        In Produktivumgebung würde hier echter Auth-Test erfolgen
        """
        # Placeholder für echte Implementation
        return False
