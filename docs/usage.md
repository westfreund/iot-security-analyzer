# Verwendungsanleitung - IoT Security Analyzer

## 📖 Übersicht

Diese Anleitung beschreibt die Verwendung des IoT Security Analyzers zur Durchführung von Sicherheitsanalysen auf IoT-Geräten.

## 🚀 Schnellstart

### Installation

```bash
# Repository klonen
git clone <repository-url>
cd IOT_HACKING

# Abhängigkeiten installieren
pip install -r requirements.txt

# Berechtigung für Hauptprogramm setzen (Linux/macOS)
chmod +x iot_analyzer.py
```

### Erste Analyse

```bash
# Interaktiver Modus (empfohlen für Einsteiger)
python iot_analyzer.py --interactive

# Schnelle Analyse einer IP-Adresse
python iot_analyzer.py --ip 192.168.1.100
```

## 💻 Verwendungsmodi

### 1. Interaktiver Modus

Der interaktive Modus führt Sie durch alle Optionen:

```bash
python iot_analyzer.py --interactive
```

Sie werden aufgefordert:
1. Zielgerät anzugeben (IP oder MAC)
2. Bedrohungsarten auszuwählen
3. Scan-Intensität zu wählen
4. Optional: Profil zu speichern

### 2. Kommandozeilen-Modus

Direkte Angabe aller Parameter:

```bash
# Basis-Scan
python iot_analyzer.py --ip 192.168.1.100

# Mit spezifischen Bedrohungen
python iot_analyzer.py --ip 192.168.1.100 --threats network_scan,mitm,default_creds

# Mit MAC-Adresse
python iot_analyzer.py --mac AA:BB:CC:DD:EE:FF

# Mit angepasster Intensität
python iot_analyzer.py --ip 192.168.1.100 --intensity deep
```

### 3. Profil-Modus

Verwenden Sie gespeicherte Profile:

```bash
# Mit vordefiniertem Profil
python iot_analyzer.py --ip 192.168.1.100 --profile config/profiles/quick_scan.json

# Oder nur Profilname
python iot_analyzer.py --ip 192.168.1.100 --profile quick_scan
```

## 🎯 Befehlszeilen-Optionen

### Ziel-Definition

```bash
--ip IP_ADDRESS          # IP-Adresse des Zielgeräts
--mac MAC_ADDRESS        # MAC-Adresse (Format: AA:BB:CC:DD:EE:FF)
```

### Bedrohungsauswahl

```bash
--threats THREAT_LIST    # Komma-getrennte Liste
                        # Beispiel: network_scan,mitm,dos

--list-threats          # Zeigt alle verfügbaren Bedrohungen
```

**Verfügbare Bedrohungen**:
- `network_scan` - Port- und Service-Scanning
- `mitm` - Man-in-the-Middle Anfälligkeit
- `default_creds` - Standard-Zugangsdaten
- `weak_encryption` - Schwache Verschlüsselung
- `dos` - Denial-of-Service Anfälligkeit

### Scan-Optionen

```bash
--intensity LEVEL       # quick, standard, deep
--timeout SECONDS       # Max. Zeit pro Test (default: 300)
```

**Intensitäts-Stufen**:

| Stufe | Dauer | Ports | Tiefe | Verwendung |
|-------|-------|-------|-------|------------|
| quick | ~2 Min | 6 | Oberflächlich | Schnelle Übersicht |
| standard | ~5 Min | 14 | Normal | Standard-Audit |
| deep | ~15 Min | 20+ | Gründlich | Vollständiges Audit |

### Output-Optionen

```bash
--output DIR            # Ausgabeverzeichnis (default: reports/)
--format FORMAT         # markdown, json, html
--verbose              # Ausführliche Ausgabe
```

### Profile

```bash
--profile PATH          # Profil laden
--list-profiles        # Verfügbare Profile anzeigen
```

### Sonstige

```bash
--interactive, -i      # Interaktiver Modus
--version             # Version anzeigen
--help, -h            # Hilfe anzeigen
```

## 📋 Verwendungsbeispiele

### Beispiel 1: Schnelle Überprüfung

```bash
python iot_analyzer.py --ip 192.168.1.100 --intensity quick
```

Führt einen schnellen Scan durch (~2 Minuten).

### Beispiel 2: Spezifische Bedrohungen

```bash
python iot_analyzer.py \
  --ip 192.168.1.100 \
  --threats default_creds,weak_encryption \
  --verbose
```

Prüft nur Default-Credentials und schwache Verschlüsselung.

### Beispiel 3: Vollständiger Security-Audit

```bash
python iot_analyzer.py \
  --ip 192.168.1.100 \
  --profile full_scan \
  --output audits/2026-05 \
  --format markdown
```

Führt vollständigen Scan mit vordefiniertem Profil durch.

### Beispiel 4: Mehrere Geräte scannen

```bash
#!/bin/bash
# scan_network.sh

for ip in 192.168.1.{100..110}; do
    echo "Scanning $ip..."
    python iot_analyzer.py \
      --ip $ip \
      --profile quick_scan \
      --output reports/network_scan/
done
```

### Beispiel 5: Kritische Bedrohungen

```bash
python iot_analyzer.py \
  --ip 192.168.1.100 \
  --threats default_creds,mitm \
  --intensity deep
```

Fokussiert auf die kritischsten Bedrohungen.

## 📊 Report-Interpretation

### Report-Struktur

Jeder Report enthält:

1. **Kurzzusammenfassung**
   - Risikostufe (Kritisch/Hoch/Mittel/Niedrig)
   - Anzahl gefundener Schwachstellen
   - Kategorisierung nach Severity

2. **Gefundene Schwachstellen**
   - Gruppiert nach Kritikalität
   - Beschreibung des Problems
   - Nachweise (Evidence)
   - Empfehlungen

3. **Geprüfte Bedrohungsarten**
   - Liste aller durchgeführten Tests
   - Status (erfolgreich/fehlgeschlagen)

### Risikostufen

| Stufe | Symbol | Bedeutung |
|-------|--------|-----------|
| Kritisch | 🔴 | Sofortiges Handeln erforderlich |
| Hoch | 🟠 | Dringende Maßnahmen empfohlen |
| Mittel | 🟡 | Maßnahmen zeitnah ergreifen |
| Niedrig | 🟢 | Geringfügige Optimierung |

### Beispiel-Report

```markdown
# IoT Security Analysis Report

## Kurzzusammenfassung

**Risikostufe**: KRITISCH ⚠️

**Zusammenfassung**: ACHTUNG: 2 kritische Schwachstelle(n) gefunden! 
Sofortiges Handeln erforderlich.

**Details**: Von 5 geprüften Bedrohungsarten wurden 3 Schwachstellen identifiziert:
- 🔴 Kritisch: 2
- 🟠 Hoch: 1
- 🟡 Mittel: 0
- 🟢 Niedrig: 0

---

## 🔍 Gefundene Schwachstellen

### 🔴 Kritische Schwachstellen

#### Default Credentials
**Beschreibung**: Default-Credentials gefunden auf: HTTP
**Nachweise**:
- HTTP: Default-Credentials gefunden - admin:admin
**Empfehlungen**:
1. SOFORT: Ändern Sie alle Passwörter
2. Verwenden Sie starke, einzigartige Passwörter
...
```

## 🔧 Profilverwaltung

### Profil erstellen

1. Führen Sie eine Analyse im interaktiven Modus durch
2. Wählen Sie "Profil speichern"
3. Geben Sie einen Namen ein

Oder manuell:

```json
{
  "_metadata": {
    "name": "Mein Custom Scan",
    "description": "Beschreibung"
  },
  "threats": ["network_scan", "mitm"],
  "scan_intensity": "standard",
  "timeout": 300
}
```

Speichern unter: `config/profiles/mein_scan.json`

### Profil verwenden

```bash
python iot_analyzer.py --ip 192.168.1.100 --profile mein_scan
```

### Vordefinierte Profile

#### quick_scan.json
- **Dauer**: ~2 Minuten
- **Bedrohungen**: 3 kritischste
- **Verwendung**: Schnelle Überprüfung

#### full_scan.json
- **Dauer**: ~15 Minuten
- **Bedrohungen**: Alle verfügbaren
- **Verwendung**: Vollständiges Audit

## 🛡️ Best Practices

### 1. Autorisierung

✅ **Immer sicherstellen**:
- Sie haben Berechtigung zum Scannen
- Es sind Ihre eigenen Geräte
- Bei Firmen: Schriftliche Genehmigung

❌ **Niemals**:
- Fremde Netzwerke scannen
- Ohne Autorisierung testen
- In Produktionsumgebungen ohne Absprache

### 2. Scan-Zeitpunkt

- **Außerhalb Geschäftszeiten**: Für tiefgehende Scans
- **Wartungsfenster nutzen**: Bei kritischen Systemen
- **Regelmäßig wiederholen**: Quartalsweise oder nach Updates

### 3. Dokumentation

- **Reports archivieren**: Für Compliance und Vergleich
- **Findings tracken**: Behebung dokumentieren
- **Wiederholungs-Scans**: Nach Behebung erneut prüfen

### 4. Eskalation

Bei kritischen Findings:
1. Sofort IT/Security-Team informieren
2. Betroffene Geräte ggf. isolieren
3. Incident-Response-Plan aktivieren
4. Dokumentieren

## 🚨 Troubleshooting

### Problem: "Keine Berechtigung"

```
PermissionError: [Errno 13] Permission denied
```

**Lösung**: Einige Scans benötigen Root/Admin:
```bash
sudo python iot_analyzer.py --ip 192.168.1.100
```

### Problem: "Connection refused"

```
ConnectionRefusedError: [Errno 61] Connection refused
```

**Ursachen**:
- Gerät ist offline
- Firewall blockiert
- Falsche IP-Adresse

**Lösung**: 
```bash
# Prüfe Erreichbarkeit
ping 192.168.1.100

# Prüfe offene Ports
nmap 192.168.1.100
```

### Problem: "Timeout"

```
TimeoutError: Scan timed out
```

**Lösung**: Timeout erhöhen:
```bash
python iot_analyzer.py --ip 192.168.1.100 --timeout 600
```

### Problem: "Unknown threat"

```
⚠️  Unbekannte Bedrohung: xyz
```

**Lösung**: Verfügbare Bedrohungen anzeigen:
```bash
python iot_analyzer.py --list-threats
```

## 📚 Weiterführende Ressourcen

- [Bedrohungsdokumentation](docs/threats/README.md)
- [Gefahrenbewertung](docs/risk_assessment.md)
- [Projekt-Dokumentation](PROJEKT_DOKUMENTATION.md)

## 💡 Tipps

1. **Starten Sie mit Quick Scan**: Verschaffen Sie sich Überblick
2. **Fokussieren Sie kritische Findings**: Priorisieren Sie nach Risiko
3. **Dokumentieren Sie Änderungen**: Für Compliance
4. **Automatisieren Sie**: Cronjobs für regelmäßige Scans
5. **Vergleichen Sie Reports**: Tracking über Zeit

## 🔄 Workflow-Empfehlung

```
1. Quick Scan durchführen
   └─→ Kritische Findings?
       ├─→ JA: Sofort beheben, dann Deep Scan
       └─→ NEIN: Standard Scan für Details

2. Findings dokumentieren
   └─→ Tickets erstellen
       └─→ Prioritäten setzen

3. Maßnahmen umsetzen
   └─→ Änderungen dokumentieren

4. Wiederholungs-Scan
   └─→ Verifizierung der Behebung

5. Regelmäßige Scans
   └─→ Quartalsweise oder nach Updates
```

---

**Bei Fragen**: Issue im GitHub-Repository öffnen  
**Support**: siehe README.md
