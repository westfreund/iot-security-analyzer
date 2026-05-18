# Network Scanning

## 📖 Übersicht

Network Scanning bezeichnet das systematische Durchsuchen eines Netzwerks nach aktiven Hosts, offenen Ports und verfügbaren Diensten. Dies ist oft der erste Schritt bei einem Angriff auf IoT-Geräte.

## 📅 Historischer Hintergrund

**Zeitpunkt der Entdeckung**: Anfang der 1980er Jahre  
**Erste Dokumentation**: 1985 durch Morris und Thompson

Network Scanning als Technik entwickelte sich parallel zum Internet selbst. Der erste bekannte automatisierte Scanner wurde im Rahmen des Morris-Wurms (1988) eingesetzt, der als einer der ersten Internet-Würmer gilt.

### Meilensteine

- **1997**: Nmap wird von Gordon Lyon (Fyodor) veröffentlicht
- **2000s**: Massenscan-Tools werden für Botnet-Rekrutierung eingesetzt
- **2016**: Mirai-Botnet nutzt massives IPv4-Scanning zur IoT-Geräteerkennung
- **2020+**: Shodan und Censys ermöglichen weltweites IoT-Device-Mapping

## 🔍 Technische Details

### Scan-Techniken

#### 1. TCP-Scan-Varianten
- **TCP Connect Scan**: Vollständiger Verbindungsaufbau
- **SYN Scan (Half-Open)**: Nur SYN-Paket, keine vollständige Verbindung
- **FIN, NULL, Xmas Scans**: Manipulierte TCP-Flags zur Firewall-Umgehung

#### 2. UDP-Scanning
- Schwieriger aufgrund fehlender Handshake-Mechanismen
- Wichtig für IoT-Protokolle wie MQTT, CoAP, SNMP

#### 3. Service Detection
- Banner Grabbing: Identifikation durch Service-Antworten
- Version Detection: Erkennung spezifischer Software-Versionen
- OS Fingerprinting: Identifikation des Betriebssystems

### IoT-spezifische Aspekte

```python
# Typische IoT-Ports
common_iot_ports = {
    1883: "MQTT (unverschlüsselt)",
    8883: "MQTT (TLS)",
    5683: "CoAP",
    8080: "HTTP-Alt (Web-Interface)",
    23: "Telnet",
    80: "HTTP",
    443: "HTTPS",
    161: "SNMP",
    5353: "mDNS"
}
```

## ⚠️ Bedrohungsszenario

### Angriffsvektoren

1. **Reconnaissance**: Sammlung von Informationen über Netzwerktopologie
2. **Asset Discovery**: Identifikation aller IoT-Geräte
3. **Vulnerability Mapping**: Zuordnung bekannter Schwachstellen zu gefundenen Versionen
4. **Attack Surface Analysis**: Ermittlung potenzieller Angriffspunkte

### Betroffene Geräte

- Smart Home Hubs
- IP-Kameras
- Smart TVs
- Netzwerk-Drucker
- Industrielle Steuerungen (ICS/SCADA)
- Medizinische Geräte
- Smart Lighting
- Thermostaten

## 🛡️ Erkennungsmerkmale

### Netzwerk-Signaturen

```
- Ungewöhnlich hohe Anzahl an SYN-Paketen
- Sequential Port Scanning (aufeinanderfolgende Ports)
- Verbindungsversuche zu ungewöhnlichen Ports
- Kurze Verbindungsdauer (< 1 Sekunde)
- Requests von einzelnen IPs zu vielen Zielen
```

### Log-Indikatoren

```
- Fehlgeschlagene Verbindungsversuche in kurzen Intervallen
- Banner-Grab-Versuche (sofortiges Disconnect nach Banner)
- Service-Enumeration-Patterns
```

## 🔒 Gegenmaßnahmen

### Präventiv

1. **Netzwerksegmentierung**
   - Separate VLANs für IoT-Geräte
   - Firewall-Regeln zwischen Segmenten

2. **Port-Security**
   - Deaktivierung ungenutzter Dienste
   - Änderung von Standard-Ports
   - Port-Knocking für kritische Services

3. **IDS/IPS Implementation**
   - Snort/Suricata-Regeln für Scan-Detection
   - Rate-Limiting von Verbindungsversuchen

### Detektiv

```bash
# Beispiel: iptables Rate Limiting
iptables -A INPUT -p tcp --dport 22 -m state --state NEW -m recent --set
iptables -A INPUT -p tcp --dport 22 -m state --state NEW -m recent --update --seconds 60 --hitcount 4 -j DROP
```

### Reaktiv

- **Automatische Blockierung**: Fail2ban, DenyHosts
- **Honeypot-Deployment**: Ablenkung von echten Systemen
- **Alert-Mechanismen**: SIEM-Integration

## 📊 Risikobewertung

| Aspekt | Bewertung |
|--------|-----------|
| **Häufigkeit** | ⭐⭐⭐⭐⭐ Sehr hoch |
| **Technische Komplexität** | ⭐⭐ Niedrig |
| **Erkennbarkeit** | ⭐⭐⭐⭐ Gut erkennbar |
| **Schadenspotential** | ⭐⭐⭐ Mittel (Vorstufe zu Angriffen) |

## 📚 Referenzen und Quellen

1. Lyon, G. F. (2009). *Nmap Network Scanning: The Official Nmap Project Guide to Network Discovery and Security Scanning*. Insecure.Com LLC.

2. Shodan Search Engine. (n.d.). Retrieved from https://www.shodan.io

3. Antonakakis, M., et al. (2017). "Understanding the Mirai Botnet." *USENIX Security Symposium*. 
   https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis

4. NIST Special Publication 800-115. (2008). "Technical Guide to Information Security Testing and Assessment."
   https://csrc.nist.gov/publications/detail/sp/800-115/final

5. OWASP. (2018). "OWASP IoT Top 10 2018."
   https://owasp.org/www-pdf-archive/OWASP-IoT-Top-10-2018-final.pdf

6. Durumeric, Z., et al. (2013). "ZMap: Fast Internet-wide Scanning and Its Security Applications." *USENIX Security*.
   https://zmap.io/paper.html

7. CVE Details - Port Scanning related vulnerabilities.
   https://www.cvedetails.com

## 🔗 Verwandte Bedrohungen

- [Brute Force Attacks](17_brute_force.md)
- [Default Credentials](16_default_credentials.md)
- [Service Exploitation](48_info_disclosure.md)
