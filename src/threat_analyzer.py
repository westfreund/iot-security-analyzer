"""
Threat Analyzer
Analysiert verschiedene Bedrohungsarten für IoT-Geräte
"""

import time
from datetime import datetime
from typing import Dict, List
from pathlib import Path

from src.threats.network_scanner import NetworkScanner
from src.threats.mitm_detector import MITMDetector
from src.threats.default_cred_checker import DefaultCredChecker
from src.threats.weak_encryption_detector import WeakEncryptionDetector
from src.threats.dos_tester import DoSTester


class ThreatAnalyzer:
    """Hauptklasse für die Bedrohungsanalyse"""
    
    # Verfügbare Bedrohungen und ihre Metadaten
    THREATS = {
        "network_scan": {
            "name": "Network Scanning",
            "description": "Erkennt offene Ports und Dienste",
            "risk": "high",
            "category": "reconnaissance",
            "class": NetworkScanner
        },
        "mitm": {
            "name": "Man-in-the-Middle Detection",
            "description": "Prüft auf MITM-Anfälligkeit",
            "risk": "critical",
            "category": "network",
            "class": MITMDetector
        },
        "default_creds": {
            "name": "Default Credentials",
            "description": "Testet bekannte Standard-Zugangsdaten",
            "risk": "critical",
            "category": "authentication",
            "class": DefaultCredChecker
        },
        "weak_encryption": {
            "name": "Weak Encryption",
            "description": "Identifiziert schwache Verschlüsselung",
            "risk": "high",
            "category": "cryptography",
            "class": WeakEncryptionDetector
        },
        "dos": {
            "name": "DoS Vulnerability",
            "description": "Prüft Anfälligkeit für Denial-of-Service",
            "risk": "high",
            "category": "availability",
            "class": DoSTester
        },
    }
    
    def __init__(self):
        self.results = {}
        self.start_time = None
        self.end_time = None
    
    def list_available_threats(self) -> List[Dict]:
        """Listet alle verfügbaren Bedrohungen auf"""
        threats_list = []
        for threat_id, threat_info in self.THREATS.items():
            threats_list.append({
                "id": threat_id,
                "name": threat_info["name"],
                "description": threat_info["description"],
                "risk": threat_info["risk"],
                "category": threat_info["category"]
            })
        return threats_list
    
    def analyze(self, config: Dict) -> Dict:
        """Führt die Analyse durch"""
        self.start_time = datetime.now()
        self.results = {
            "timestamp": self.start_time.isoformat(),
            "target": config["target"],
            "config": {
                "scan_intensity": config["scan_intensity"],
                "timeout": config["timeout"]
            },
            "threats_analyzed": [],
            "summary": {
                "total_threats": 0,
                "critical_findings": 0,
                "high_findings": 0,
                "medium_findings": 0,
                "low_findings": 0
            },
            "findings": []
        }
        
        threats_to_check = config.get("threats", [])
        if not threats_to_check:
            # Wenn keine Bedrohungen angegeben, alle verwenden
            threats_to_check = list(self.THREATS.keys())
        
        print(f"\n🔍 Analysiere {len(threats_to_check)} Bedrohungsarten...\n")
        
        for i, threat_id in enumerate(threats_to_check, 1):
            if threat_id not in self.THREATS:
                print(f"⚠️  Unbekannte Bedrohung: {threat_id}")
                continue
            
            threat_info = self.THREATS[threat_id]
            print(f"[{i}/{len(threats_to_check)}] {threat_info['name']}...", end=" ", flush=True)
            
            try:
                # Instanziiere Threat-Checker
                checker = threat_info["class"](config)
                
                # Führe Analyse durch
                result = checker.analyze()
                
                # Speichere Ergebnis
                self.results["threats_analyzed"].append({
                    "id": threat_id,
                    "name": threat_info["name"],
                    "risk": threat_info["risk"],
                    "status": "completed",
                    "timestamp": datetime.now().isoformat()
                })
                
                # Verarbeite Findings
                if result.get("vulnerable"):
                    severity = result.get("severity", threat_info["risk"])
                    finding = {
                        "threat_id": threat_id,
                        "threat_name": threat_info["name"],
                        "severity": severity,
                        "vulnerable": True,
                        "details": result.get("details", ""),
                        "evidence": result.get("evidence", []),
                        "recommendations": result.get("recommendations", [])
                    }
                    self.results["findings"].append(finding)
                    
                    # Update summary
                    severity_key = f"{severity}_findings"
                    if severity_key in self.results["summary"]:
                        self.results["summary"][severity_key] += 1
                    
                    print(f"⚠️  GEFUNDEN ({severity})")
                else:
                    print("✓ OK")
                
            except Exception as e:
                print(f"❌ FEHLER: {str(e)}")
                self.results["threats_analyzed"].append({
                    "id": threat_id,
                    "name": threat_info["name"],
                    "status": "error",
                    "error": str(e),
                    "timestamp": datetime.now().isoformat()
                })
            
            # Kleine Pause zwischen Tests
            if i < len(threats_to_check):
                time.sleep(0.5)
        
        self.end_time = datetime.now()
        self.results["duration_seconds"] = (self.end_time - self.start_time).total_seconds()
        self.results["summary"]["total_threats"] = len(threats_to_check)
        
        return self.results
    
    def get_results(self) -> Dict:
        """Gibt die Analyseergebnisse zurück"""
        return self.results
