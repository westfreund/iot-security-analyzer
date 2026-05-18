# Security Policy

## Supported Versions

Wir bieten Sicherheitsupdates für folgende Versionen:

| Version | Unterstützt          |
| ------- | -------------------- |
| 1.0.x   | :white_check_mark:   |
| < 1.0   | :x:                  |

## Reporting a Vulnerability

Wir nehmen Sicherheit sehr ernst. Wenn Sie eine Sicherheitslücke in diesem Projekt gefunden haben, bitten wir Sie, diese verantwortungsvoll offenzulegen.

### Wie Sie eine Sicherheitslücke melden

**BITTE ERSTELLEN SIE KEIN ÖFFENTLICHES ISSUE FÜR SICHERHEITSLÜCKEN**

Stattdessen:

1. **GitHub Security Advisory** (bevorzugt)
   - Gehen Sie zu: https://github.com/westfreund/iot-security-analyzer/security/advisories
   - Klicken Sie auf "New draft security advisory"
   - Füllen Sie die Details aus

2. **E-Mail** (alternativ)
   - Senden Sie eine E-Mail an: [Ihre-Security-Email]
   - Verwenden Sie PGP-Verschlüsselung wenn möglich
   - Betreff: "[SECURITY] IoT Security Analyzer - [Kurze Beschreibung]"

### Was in den Report aufnehmen

Bitte geben Sie folgende Informationen an:

- **Beschreibung der Schwachstelle**
- **Schritte zur Reproduktion**
- **Betroffene Versionen**
- **Mögliche Auswirkungen**
- **Vorgeschlagene Lösung** (falls vorhanden)
- **CVE-ID** (falls bereits zugewiesen)

### Was Sie erwarten können

- **Bestätigung**: Innerhalb von 48 Stunden
- **Erste Einschätzung**: Innerhalb von 5 Werktagen
- **Regelmäßige Updates**: Über den Fortschritt der Behebung
- **Koordinierte Offenlegung**: Wir arbeiten mit Ihnen zusammen, um einen angemessenen Zeitrahmen festzulegen

### Security-Fixes

- Kritische Schwachstellen werden priorisiert
- Fixes werden als Security-Advisory veröffentlicht
- Patches werden für unterstützte Versionen bereitgestellt
- CVEs werden bei Bedarf beantragt

### Responsible Disclosure

Wir folgen dem Prinzip der "Coordinated Vulnerability Disclosure":

1. **Meldung**: Sie melden uns die Schwachstelle privat
2. **Bestätigung**: Wir bestätigen und analysieren
3. **Fix**: Wir entwickeln und testen einen Fix
4. **Release**: Wir veröffentlichen das Update
5. **Offenlegung**: Nach angemessener Zeit wird die Schwachstelle öffentlich gemacht

Typischer Zeitrahmen: 90 Tage, kann nach Absprache angepasst werden.

### Hall of Fame

Wir danken folgenden Security-Researchern für verantwortungsvolle Offenlegung:

- (Noch keine Einträge)

### Out of Scope

Folgende Bereiche sind **nicht** Teil unseres Security-Programms:

- Social Engineering
- Denial of Service (außer bei kritischen Ressourcen-Leaks)
- Schwachstellen in Dependencies (bitte direkt an Upstream melden)
- Theoretische Schwachstellen ohne praktische Ausnutzbarkeit

### Bug Bounty

Aktuell bieten wir kein Bug-Bounty-Programm an. Wir würdigen jedoch Beiträge in unserer Hall of Fame und in Release Notes.

## Sicherheits-Best-Practices für Benutzer

### Beim Einsatz des Tools

1. **Autorisierung**: Scannen Sie nur Geräte, für die Sie berechtigt sind
2. **Isolation**: Führen Sie Scans in isolierten Test-Umgebungen durch
3. **Updates**: Halten Sie das Tool aktuell
4. **Credentials**: Speichern Sie keine Zugangsdaten im Repository
5. **Reports**: Behandeln Sie Reports als vertraulich

### Bekannte Einschränkungen

- Das Tool führt aktive Scans durch - dies kann Logs generieren
- Einige Tests können als Angriff erkannt werden
- False Positives sind möglich
- Nicht alle Schwachstellen werden erkannt

### Empfohlene Konfiguration

```json
{
  "security": {
    "max_scan_intensity": "standard",
    "timeout": 300,
    "respect_robots_txt": true,
    "user_agent": "IoT-Security-Analyzer/1.0 (Security-Audit)"
  }
}
```

## Compliance

### Rechtliche Hinweise

Die Verwendung dieses Tools unterliegt:
- Computer Fraud and Abuse Act (CFAA) - USA
- Computer Misuse Act - UK
- §202a-c StGB - Deutschland
- Ähnlichen Gesetzen in anderen Jurisdiktionen

**Verwenden Sie dieses Tool nur mit expliziter Genehmigung.**

### Datenschutz

- Das Tool sammelt keine Telemetrie
- Reports werden lokal gespeichert
- Keine Daten werden an externe Server gesendet
- DSGVO-konform bei sachgemäßer Verwendung

## Kontakt

Für Sicherheitsfragen:
- Security Advisory: https://github.com/westfreund/iot-security-analyzer/security/advisories
- Allgemeine Fragen: https://github.com/westfreund/iot-security-analyzer/issues

Bitte verwenden Sie **keine** Issues für Sicherheitslücken!

---

**Letzte Aktualisierung**: 18. Mai 2026  
**Version**: 1.0
