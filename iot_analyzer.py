#!/usr/bin/env python3
"""
IoT Security Analyzer
Hauptprogramm zur Analyse von Sicherheitsbedrohungen für IoT-Geräte
"""

import argparse
import sys
import json
from pathlib import Path
from datetime import datetime

from src.config_manager import ConfigManager
from src.threat_analyzer import ThreatAnalyzer
from src.report_generator import ReportGenerator


__version__ = "1.0.0"
__author__ = "IoT Security Project"


class IoTAnalyzer:
    """Hauptklasse für den IoT Security Analyzer"""
    
    def __init__(self):
        self.config_manager = ConfigManager()
        self.threat_analyzer = ThreatAnalyzer()
        self.report_generator = ReportGenerator()
        
    def run_interactive(self):
        """Interaktiver Modus für Benutzerführung"""
        print("=" * 60)
        print("IoT Security Analyzer - Interaktiver Modus")
        print("=" * 60)
        print()
        
        # Zielgerät auswählen
        print("1. Zielgerät definieren")
        print("-" * 40)
        choice = input("Eingabe per (1) IP-Adresse oder (2) MAC-Adresse? [1]: ").strip() or "1"
        
        if choice == "1":
            ip = input("IP-Adresse eingeben: ").strip()
            self.config_manager.set_target(ip=ip)
        else:
            mac = input("MAC-Adresse eingeben (Format: AA:BB:CC:DD:EE:FF): ").strip()
            self.config_manager.set_target(mac=mac)
        
        print()
        
        # Bedrohungen auswählen
        print("2. Bedrohungsarten auswählen")
        print("-" * 40)
        threats = self.threat_analyzer.list_available_threats()
        
        print("Verfügbare Bedrohungen:")
        for i, threat in enumerate(threats, 1):
            print(f"  {i:2d}. {threat['name']:30s} (Risiko: {threat['risk']})")
        
        print()
        print("Optionen:")
        print("  - 'all' für alle Bedrohungen")
        print("  - Nummern mit Komma getrennt (z.B.: 1,3,5)")
        print("  - 'critical' für nur kritische Bedrohungen")
        
        selection = input("\nAuswahl: ").strip()
        
        selected_threats = []
        if selection.lower() == "all":
            selected_threats = [t['id'] for t in threats]
        elif selection.lower() == "critical":
            selected_threats = [t['id'] for t in threats if t['risk'] == 'critical']
        else:
            try:
                indices = [int(x.strip()) - 1 for x in selection.split(",")]
                selected_threats = [threats[i]['id'] for i in indices]
            except (ValueError, IndexError):
                print("⚠️  Ungültige Auswahl. Verwende alle Bedrohungen.")
                selected_threats = [t['id'] for t in threats]
        
        self.config_manager.set_threats(selected_threats)
        
        print()
        
        # Scan-Intensität
        print("3. Scan-Intensität")
        print("-" * 40)
        print("  1. Quick Scan (schnell, oberflächlich)")
        print("  2. Standard Scan (ausgewogen)")
        print("  3. Deep Scan (langsam, gründlich)")
        
        intensity = input("\nAuswahl [2]: ").strip() or "2"
        intensity_map = {"1": "quick", "2": "standard", "3": "deep"}
        self.config_manager.set_intensity(intensity_map.get(intensity, "standard"))
        
        print()
        
        # Profil speichern?
        save_profile = input("Möchten Sie diese Konfiguration als Profil speichern? [j/N]: ").strip().lower()
        if save_profile in ['j', 'ja', 'y', 'yes']:
            profile_name = input("Profilname: ").strip()
            self.config_manager.save_profile(profile_name)
            print(f"✓ Profil '{profile_name}' gespeichert.")
        
        print()
        print("=" * 60)
        print("Starte Analyse...")
        print("=" * 60)
        
        # Analyse durchführen
        return self.run_analysis()
    
    def run_analysis(self):
        """Führt die Analyse durch"""
        config = self.config_manager.get_config()
        
        print(f"\n🎯 Ziel: {config.get('target', {}).get('ip', config.get('target', {}).get('mac', 'Unbekannt'))}")
        print(f"🔍 Bedrohungen: {len(config.get('threats', []))}")
        print(f"⚡ Intensität: {config.get('scan_intensity', 'standard')}")
        print()
        
        # Analyse starten
        results = self.threat_analyzer.analyze(config)
        
        # Report generieren
        report_path = self.report_generator.generate_report(config, results)
        
        print()
        print("=" * 60)
        print("✅ Analyse abgeschlossen!")
        print(f"📄 Report gespeichert: {report_path}")
        print("=" * 60)
        
        return 0
    
    def run_from_profile(self, profile_path):
        """Führt Analyse mit gespeichertem Profil durch"""
        print(f"📁 Lade Profil: {profile_path}")
        
        if not self.config_manager.load_profile(profile_path):
            print(f"❌ Fehler beim Laden des Profils: {profile_path}")
            return 1
        
        print("✓ Profil geladen")
        return self.run_analysis()


def main():
    """Haupteinstiegspunkt"""
    parser = argparse.ArgumentParser(
        description="IoT Security Analyzer - Analyse von Sicherheitsbedrohungen für IoT-Geräte",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Beispiele:
  %(prog)s --ip 192.168.1.100
  %(prog)s --mac AA:BB:CC:DD:EE:FF --threats network_scan,mitm
  %(prog)s --profile profiles/full_scan.json
  %(prog)s --interactive
  
Weitere Informationen: https://github.com/yourusername/IOT_HACKING
        """
    )
    
    # Ziel-Gruppe
    target_group = parser.add_mutually_exclusive_group()
    target_group.add_argument(
        "--ip",
        help="IP-Adresse des Zielgeräts"
    )
    target_group.add_argument(
        "--mac",
        help="MAC-Adresse des Zielgeräts"
    )
    
    # Bedrohungen
    parser.add_argument(
        "--threats",
        help="Komma-getrennte Liste von Bedrohungs-IDs (z.B.: network_scan,mitm,dos)"
    )
    
    # Profile
    parser.add_argument(
        "--profile",
        help="Pfad zu einem Konfigurations-Profil"
    )
    
    parser.add_argument(
        "--list-profiles",
        action="store_true",
        help="Listet verfügbare Profile auf"
    )
    
    # Scan-Optionen
    parser.add_argument(
        "--intensity",
        choices=["quick", "standard", "deep"],
        default="standard",
        help="Scan-Intensität (default: standard)"
    )
    
    parser.add_argument(
        "--timeout",
        type=int,
        default=300,
        help="Timeout in Sekunden (default: 300)"
    )
    
    # Output
    parser.add_argument(
        "--output",
        default="reports",
        help="Ausgabeverzeichnis für Reports (default: reports/)"
    )
    
    parser.add_argument(
        "--format",
        choices=["markdown", "json", "html"],
        default="markdown",
        help="Report-Format (default: markdown)"
    )
    
    # Modi
    parser.add_argument(
        "--interactive",
        "-i",
        action="store_true",
        help="Interaktiver Modus mit Benutzerführung"
    )
    
    parser.add_argument(
        "--list-threats",
        action="store_true",
        help="Listet alle verfügbaren Bedrohungen auf"
    )
    
    # Sonstige
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}"
    )
    
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Ausführliche Ausgabe"
    )
    
    args = parser.parse_args()
    
    analyzer = IoTAnalyzer()
    
    # Verschiedene Modi
    if args.list_threats:
        print("Verfügbare Bedrohungen:")
        print("=" * 60)
        threats = analyzer.threat_analyzer.list_available_threats()
        for threat in threats:
            risk_emoji = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(threat['risk'], "⚪")
            print(f"{risk_emoji} {threat['id']:25s} - {threat['name']}")
            if args.verbose:
                print(f"   {threat['description']}")
                print()
        return 0
    
    if args.list_profiles:
        print("Verfügbare Profile:")
        print("=" * 60)
        profiles = analyzer.config_manager.list_profiles()
        for profile in profiles:
            print(f"  • {profile}")
        return 0
    
    if args.interactive:
        return analyzer.run_interactive()
    
    if args.profile:
        return analyzer.run_from_profile(args.profile)
    
    # Standard-Modus: Kommandozeilen-Parameter
    if not args.ip and not args.mac:
        parser.print_help()
        print("\n❌ Fehler: Bitte IP-Adresse (--ip) oder MAC-Adresse (--mac) angeben")
        print("   Oder verwenden Sie --interactive für den interaktiven Modus")
        return 1
    
    # Konfiguration setzen
    if args.ip:
        analyzer.config_manager.set_target(ip=args.ip)
    else:
        analyzer.config_manager.set_target(mac=args.mac)
    
    if args.threats:
        threat_list = [t.strip() for t in args.threats.split(",")]
        analyzer.config_manager.set_threats(threat_list)
    
    analyzer.config_manager.set_intensity(args.intensity)
    analyzer.config_manager.config['timeout'] = args.timeout
    analyzer.config_manager.config['output_dir'] = args.output
    analyzer.config_manager.config['report_format'] = args.format
    analyzer.config_manager.config['verbose'] = args.verbose
    
    return analyzer.run_analysis()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Abbruch durch Benutzer")
        sys.exit(130)
    except Exception as e:
        print(f"\n❌ Fehler: {e}")
        if "--verbose" in sys.argv or "-v" in sys.argv:
            import traceback
            traceback.print_exc()
        sys.exit(1)
