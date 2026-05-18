# IoT Security Analyzer

Ein umfassendes Tool zur Analyse von Sicherheitsbedrohungen für IoT-Geräte im lokalen Netzwerk.

## 📋 Übersicht

Dieses Projekt bietet eine strukturierte Analyse von Sicherheitsbedrohungen für IoT-Geräte, die per LAN im lokalen Netzwerk verbunden sind. Es kombiniert theoretisches Wissen über Bedrohungen mit praktischen Analysetools.

## 🎯 Funktionen

- **Umfassende Bedrohungsdatenbank**: Detaillierte Dokumentation aller bekannten IoT-Bedrohungen
- **Flexible Geräteerkennung**: Analyse per MAC-Adresse oder IP-Adresse
- **Modulare Bedrohungsauswahl**: Wählen Sie spezifische Bedrohungsarten zur Analyse
- **Profilbasierte Konfiguration**: Speichern und laden Sie verschiedene Analyseprofile
- **Automatische Protokollierung**: Jede Analyse wird mit Zusammenfassung protokolliert
- **Gefahrenbewertung**: Risikobewertung für jede identifizierte Bedrohung

## 📚 Dokumentation

- [Übersicht IoT-Bedrohungen](docs/threats/README.md)
- [Gefahrenbewertung](docs/risk_assessment.md)
- [Verwendungsanleitung](docs/usage.md)

## 🚀 Installation

```bash
# Repository klonen
git clone <repository-url>
cd IOT_HACKING

# Abhängigkeiten installieren
pip install -r requirements.txt
```

## 💻 Verwendung

### Grundlegende Verwendung

```bash
# Analyse mit Standard-Konfiguration
python iot_analyzer.py --ip 192.168.1.100

# Analyse mit spezifischem Profil
python iot_analyzer.py --profile profiles/full_scan.json

# Interaktiver Modus
python iot_analyzer.py --interactive
```

### Konfigurationsoptionen

```bash
# MAC-Adresse angeben
python iot_analyzer.py --mac AA:BB:CC:DD:EE:FF

# Spezifische Bedrohungen auswählen
python iot_analyzer.py --ip 192.168.1.100 --threats network_scan,mitm,dos

# Ausgabeverzeichnis festlegen
python iot_analyzer.py --ip 192.168.1.100 --output reports/
```

## 📁 Projektstruktur

```
IOT_HACKING/
├── README.md
├── requirements.txt
├── iot_analyzer.py          # Hauptprogramm
├── config/
│   ├── default.json         # Standard-Konfiguration
│   └── profiles/            # Benutzerdefinierte Profile
├── src/
│   ├── config_manager.py    # Konfigurationsverwaltung
│   ├── threat_analyzer.py   # Bedrohungsanalyse
│   ├── report_generator.py  # Protokollerstellung
│   └── threats/             # Bedrohungsmodule
├── docs/
│   ├── threats/             # Bedrohungsdokumentation
│   ├── risk_assessment.md   # Gefahrenbewertung
│   └── usage.md             # Ausführliche Anleitung
└── reports/                 # Analysereports (generiert)
```

## 🔒 Wichtige Hinweise

- **Nur für autorisierte Tests**: Verwenden Sie dieses Tool nur auf Geräten, für die Sie eine Berechtigung haben
- **Lokales Netzwerk**: Konzipiert für Tests im lokalen Netzwerk
- **Bildungszwecke**: Primär für Sicherheitsforschung und Bildung gedacht

## 📄 Lizenz

MIT License - siehe LICENSE-Datei für Details

## 🤝 Beiträge

Beiträge sind willkommen! Bitte lesen Sie CONTRIBUTING.md für Details zum Prozess.

## 📞 Kontakt

Für Fragen oder Anregungen öffnen Sie bitte ein Issue im Repository.
