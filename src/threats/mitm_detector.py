"""
MITM Detector
Prüft auf Man-in-the-Middle Anfälligkeiten
"""

import socket
import ssl
from typing import Dict
from urllib.parse import urlparse


class MITMDetector:
    """Erkennt MITM-Anfälligkeiten"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.target = config["target"]["ip"]
        self.timeout = config.get("thresholds", {}).get("response_timeout", 5)
    
    def analyze(self) -> Dict:
        """Analysiert MITM-Anfälligkeit"""
        vulnerabilities = []
        evidence = []
        
        # Prüfe HTTP (unverschlüsselt)
        if self._check_http():
            vulnerabilities.append("http")
            evidence.append("Gerät akzeptiert unverschlüsselte HTTP-Verbindungen")
        
        # Prüfe TLS/SSL Konfiguration
        ssl_result = self._check_ssl_tls()
        if ssl_result["vulnerable"]:
            vulnerabilities.append("weak_ssl")
            evidence.extend(ssl_result["issues"])
        
        # Prüfe MQTT (unverschlüsselt)
        if self._check_mqtt_unsecured():
            vulnerabilities.append("mqtt_unsecured")
            evidence.append("MQTT-Port 1883 (unverschlüsselt) ist offen")
        
        vulnerable = len(vulnerabilities) > 0
        
        # Severity bestimmen
        severity = "low"
        if "mqtt_unsecured" in vulnerabilities or "weak_ssl" in vulnerabilities:
            severity = "critical"
        elif "http" in vulnerabilities:
            severity = "high"
        
        recommendations = [
            "Verwenden Sie ausschließlich verschlüsselte Verbindungen (HTTPS, MQTTS)",
            "Aktivieren Sie TLS 1.2 oder höher",
            "Deaktivieren Sie veraltete Protokolle (SSL 2.0, SSL 3.0, TLS 1.0)",
            "Implementieren Sie Certificate Pinning",
            "Nutzen Sie Mutual TLS (mTLS) für zusätzliche Sicherheit"
        ]
        
        return {
            "vulnerable": vulnerable,
            "severity": severity,
            "details": f"MITM-Anfälligkeiten gefunden: {', '.join(vulnerabilities) if vulnerabilities else 'keine'}",
            "evidence": evidence,
            "recommendations": recommendations if vulnerable else []
        }
    
    def _check_http(self) -> bool:
        """Prüft ob HTTP (Port 80) offen ist"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target, 80))
            sock.close()
            return result == 0
        except:
            return False
    
    def _check_ssl_tls(self) -> Dict:
        """Prüft SSL/TLS Konfiguration"""
        issues = []
        vulnerable = False
        
        # Prüfe ob HTTPS verfügbar ist
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            
            if sock.connect_ex((self.target, 443)) == 0:
                # Versuche SSL-Verbindung
                context = ssl.create_default_context()
                context.check_hostname = False
                context.verify_mode = ssl.CERT_NONE
                
                try:
                    with context.wrap_socket(sock, server_hostname=self.target) as ssock:
                        version = ssock.version()
                        cipher = ssock.cipher()
                        
                        # Prüfe TLS-Version
                        if version in ["SSLv2", "SSLv3", "TLSv1", "TLSv1.1"]:
                            vulnerable = True
                            issues.append(f"Veraltete TLS-Version: {version}")
                        
                        # Prüfe Cipher
                        if cipher and "RC4" in cipher[0]:
                            vulnerable = True
                            issues.append("Schwache Cipher Suite (RC4)")
                        
                        # Keine Zertifikatsvalidierung = anfällig
                        issues.append("Zertifikatsvalidierung sollte aktiviert sein")
                        vulnerable = True
                        
                except ssl.SSLError as e:
                    issues.append(f"SSL-Fehler: {str(e)}")
                    vulnerable = True
            
            sock.close()
        except Exception as e:
            pass
        
        return {
            "vulnerable": vulnerable,
            "issues": issues
        }
    
    def _check_mqtt_unsecured(self) -> bool:
        """Prüft ob unverschlüsselter MQTT-Port offen ist"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target, 1883))
            sock.close()
            return result == 0
        except:
            return False
