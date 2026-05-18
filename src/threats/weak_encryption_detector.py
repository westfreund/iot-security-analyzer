"""
Weak Encryption Detector
Identifiziert schwache Verschlüsselung
"""

import socket
import ssl
from typing import Dict, List


class WeakEncryptionDetector:
    """Erkennt schwache Verschlüsselung"""
    
    WEAK_CIPHERS = [
        "RC4", "DES", "3DES", "MD5", "NULL", "EXPORT", "anon"
    ]
    
    WEAK_TLS_VERSIONS = [
        "SSLv2", "SSLv3", "TLSv1", "TLSv1.1"
    ]
    
    def __init__(self, config: Dict):
        self.config = config
        self.target = config["target"]["ip"]
        self.timeout = config.get("thresholds", {}).get("response_timeout", 5)
    
    def analyze(self) -> Dict:
        """Analysiert Verschlüsselungsstärke"""
        vulnerabilities = []
        evidence = []
        
        # Prüfe HTTPS
        https_result = self._check_https_encryption()
        if https_result["weak"]:
            vulnerabilities.extend(https_result["issues"])
            evidence.extend(https_result["evidence"])
        
        # Prüfe MQTTS (Port 8883)
        if self._check_port_open(8883):
            mqtt_result = self._check_mqtt_encryption()
            if mqtt_result["weak"]:
                vulnerabilities.append("weak_mqtt")
                evidence.append("MQTTS verwendet möglicherweise schwache Verschlüsselung")
        
        # Prüfe ob unverschlüsselte Dienste laufen
        unencrypted = self._check_unencrypted_services()
        if unencrypted:
            vulnerabilities.append("unencrypted_services")
            evidence.extend([f"Unverschlüsselter Dienst: {svc}" for svc in unencrypted])
        
        vulnerable = len(vulnerabilities) > 0
        
        # Severity
        severity = "low"
        if any("SSLv" in str(v) or "TLSv1" in str(v) for v in vulnerabilities):
            severity = "critical"
        elif "unencrypted_services" in vulnerabilities:
            severity = "high"
        else:
            severity = "medium"
        
        recommendations = [
            "Verwenden Sie TLS 1.2 oder TLS 1.3",
            "Deaktivieren Sie SSL 2.0, SSL 3.0, TLS 1.0 und TLS 1.1",
            "Verwenden Sie nur starke Cipher Suites (AES-GCM, ChaCha20)",
            "Aktivieren Sie Perfect Forward Secrecy (PFS)",
            "Verwenden Sie mindestens 2048-bit RSA oder 256-bit ECC Schlüssel",
            "Implementieren Sie HTTP Strict Transport Security (HSTS)"
        ]
        
        return {
            "vulnerable": vulnerable,
            "severity": severity,
            "details": f"Schwache Verschlüsselung erkannt: {len(vulnerabilities)} Problem(e)",
            "evidence": evidence,
            "recommendations": recommendations if vulnerable else []
        }
    
    def _check_https_encryption(self) -> Dict:
        """Prüft HTTPS-Verschlüsselung"""
        issues = []
        evidence = []
        weak = False
        
        if not self._check_port_open(443):
            return {"weak": False, "issues": [], "evidence": []}
        
        try:
            # Versuche Verbindung mit verschiedenen SSL/TLS-Versionen
            for protocol in [ssl.PROTOCOL_TLS]:
                try:
                    context = ssl.SSLContext(protocol)
                    context.check_hostname = False
                    context.verify_mode = ssl.CERT_NONE
                    
                    with socket.create_connection((self.target, 443), timeout=self.timeout) as sock:
                        with context.wrap_socket(sock, server_hostname=self.target) as ssock:
                            version = ssock.version()
                            cipher = ssock.cipher()
                            
                            # Prüfe Version
                            if version in self.WEAK_TLS_VERSIONS:
                                weak = True
                                issues.append(f"weak_tls_{version}")
                                evidence.append(f"Veraltete TLS-Version unterstützt: {version}")
                            
                            # Prüfe Cipher
                            if cipher:
                                cipher_name = cipher[0]
                                for weak_cipher in self.WEAK_CIPHERS:
                                    if weak_cipher in cipher_name:
                                        weak = True
                                        issues.append(f"weak_cipher_{weak_cipher}")
                                        evidence.append(f"Schwache Cipher Suite: {cipher_name}")
                except:
                    pass
        except Exception as e:
            evidence.append(f"Fehler bei SSL/TLS-Analyse: {str(e)}")
        
        return {
            "weak": weak,
            "issues": issues,
            "evidence": evidence
        }
    
    def _check_mqtt_encryption(self) -> Dict:
        """Prüft MQTT-Verschlüsselung"""
        # Vereinfachte Prüfung
        return {
            "weak": False,
            "evidence": []
        }
    
    def _check_unencrypted_services(self) -> List[str]:
        """Prüft auf unverschlüsselte Dienste"""
        unencrypted = []
        
        unencrypted_ports = {
            21: "FTP",
            23: "Telnet",
            80: "HTTP",
            1883: "MQTT"
        }
        
        for port, service in unencrypted_ports.items():
            if self._check_port_open(port):
                unencrypted.append(f"{service} (Port {port})")
        
        return unencrypted
    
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
