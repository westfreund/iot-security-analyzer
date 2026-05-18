"""
Network Scanner
Scannt nach offenen Ports und Diensten
"""

import socket
from typing import Dict, List


class NetworkScanner:
    """Scannt Netzwerk-Ports und Dienste"""
    
    # Häufige IoT-Ports
    IOT_PORTS = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        80: "HTTP",
        443: "HTTPS",
        161: "SNMP",
        554: "RTSP",
        1883: "MQTT",
        5353: "mDNS",
        5683: "CoAP",
        8080: "HTTP-Alt",
        8883: "MQTTS",
        8000: "HTTP-Alt",
        9000: "HTTP-Alt"
    }
    
    def __init__(self, config: Dict):
        self.config = config
        self.target = config["target"]["ip"]
        self.timeout = config.get("thresholds", {}).get("response_timeout", 2)
        self.scan_intensity = config.get("scan_intensity", "standard")
    
    def analyze(self) -> Dict:
        """Führt Port-Scan durch"""
        if not self.target:
            return {
                "vulnerable": False,
                "details": "Keine IP-Adresse angegeben"
            }
        
        # Bestimme zu scannende Ports basierend auf Intensität
        if self.scan_intensity == "quick":
            ports_to_scan = [21, 22, 23, 80, 443, 1883]
        elif self.scan_intensity == "deep":
            ports_to_scan = list(self.IOT_PORTS.keys()) + [8000, 8888, 9090]
        else:  # standard
            ports_to_scan = list(self.IOT_PORTS.keys())
        
        open_ports = []
        
        for port in ports_to_scan:
            if self._check_port(port):
                service = self.IOT_PORTS.get(port, "Unknown")
                open_ports.append({
                    "port": port,
                    "service": service,
                    "state": "open"
                })
        
        # Bewertung
        vulnerable = len(open_ports) > 0
        severity = "medium"
        
        # Kritische Ports
        critical_ports = [23, 21]  # Telnet, FTP
        if any(p["port"] in critical_ports for p in open_ports):
            severity = "critical"
        elif len(open_ports) >= 5:
            severity = "high"
        
        recommendations = []
        if vulnerable:
            recommendations.append("Schließen Sie nicht benötigte Ports")
            if any(p["port"] == 23 for p in open_ports):
                recommendations.append("DRINGEND: Deaktivieren Sie Telnet (Port 23) - verwenden Sie stattdessen SSH")
            if any(p["port"] == 21 for p in open_ports):
                recommendations.append("Deaktivieren Sie FTP (Port 21) oder verwenden Sie SFTP")
            recommendations.append("Implementieren Sie eine Firewall")
            recommendations.append("Aktivieren Sie Port-Knocking für kritische Dienste")
        
        return {
            "vulnerable": vulnerable,
            "severity": severity,
            "details": f"Gefunden: {len(open_ports)} offene Port(s)",
            "evidence": [f"Port {p['port']}: {p['service']}" for p in open_ports],
            "recommendations": recommendations,
            "open_ports": open_ports
        }
    
    def _check_port(self, port: int) -> bool:
        """Prüft ob ein Port offen ist"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target, port))
            sock.close()
            return result == 0
        except:
            return False
