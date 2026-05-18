# Man-in-the-Middle (MITM) Attacks

## 📖 Übersicht

Man-in-the-Middle (MITM) Angriffe bezeichnen eine Angriffstechnik, bei der ein Angreifer die Kommunikation zwischen zwei Parteien abfängt und potenziell manipuliert, ohne dass die beteiligten Parteien dies bemerken.

## 📅 Historischer Hintergrund

**Zeitpunkt der Entdeckung**: 1970er Jahre (theoretische Grundlagen)  
**Erste praktische Umsetzung**: 1980er Jahre  
**Begriff geprägt**: 1992 durch die Kryptographie-Community

### Historische Entwicklung

- **1976**: Diffie-Hellman-Schlüsselaustausch veröffentlicht - erste Diskussion über MITM-Anfälligkeit
- **1995**: SSL 2.0 veröffentlicht, erste Versuche MITM zu verhindern
- **2009**: Moxie Marlinspike demonstriert SSLstrip auf Black Hat
- **2011**: DigiNotar-Hack ermöglicht MITM mit gefälschten Zertifikaten
- **2014**: POODLE-Schwachstelle in SSL 3.0 entdeckt
- **2016**: Weitverbreitete MITM-Angriffe auf ungesicherte IoT-Kommunikation dokumentiert

### Bedeutende Vorfälle

- **KRACK (2017)**: WPA2-Schwachstelle ermöglicht MITM auf WiFi
- **BlueKeep (2019)**: RDP-Schwachstelle mit MITM-Potenzial
- **NSA QUANTUM**: Großangelegte MITM-Infrastruktur (Edward Snowden Leaks)

## 🔍 Technische Details

### Angriffstechniken

#### 1. ARP Spoofing
```
Angreifer sendet gefälschte ARP-Antworten:
Victim → Denkt, Angreifer-MAC = Gateway-IP
Gateway → Denkt, Angreifer-MAC = Victim-IP
→ Gesamter Traffic läuft über Angreifer
```

#### 2. DNS Spoofing
- Manipulation von DNS-Antworten
- Umleitung zu gefälschten Servern
- Besonders gefährlich für Update-Mechanismen

#### 3. SSL/TLS Stripping
```
Client → [HTTP] → Angreifer → [HTTPS] → Server
Client sieht nur HTTP, keine Verschlüsselung
```

#### 4. HTTPS MITM mit gefälschten Zertifikaten
- Selbstsignierte Zertifikate
- Kompromittierte Certificate Authorities
- Fehlende Certificate Pinning in IoT-Geräten

#### 5. Rogue Access Points
- Evil Twin: Gefälschter WiFi-Access-Point
- Automatische Verbindung von IoT-Geräten
- Häufig bei Smart-Home-Geräten erfolgreich

### IoT-spezifische Schwachstellen

```python
# Typische IoT-MITM-Schwachpunkte
iot_vulnerabilities = {
    "no_encryption": "Viele IoT-Geräte kommunizieren unverschlüsselt",
    "weak_tls": "Veraltete TLS-Versionen (TLS 1.0, SSL)",
    "no_cert_validation": "Keine Zertifikatsvalidierung",
    "hardcoded_certs": "Fest eingebaute Zertifikate",
    "no_pinning": "Fehlendes Certificate Pinning",
    "insecure_protocols": "MQTT, CoAP oft ohne Verschlüsselung"
}
```

### Protokoll-spezifische Angriffe

#### MQTT MITM
```
IoT-Device → MQTT Broker
Problem: MQTT standardmäßig Port 1883 unverschlüsselt
Lösung: MQTT über TLS (Port 8883)
```

#### CoAP MITM
```
CoAP verwendet UDP → schwieriger zu sichern
DTLS (Datagram TLS) oft nicht implementiert
```

## ⚠️ Bedrohungsszenario

### Angriffskette

1. **Positionierung**: Angreifer im selben Netzwerk (LAN)
2. **Traffic-Umleitung**: ARP/DNS Spoofing
3. **Interception**: Abfangen der Kommunikation
4. **Analyse**: Datenextraktion (Credentials, Tokens)
5. **Manipulation**: Befehle ändern, Firmware manipulieren

### Realistische Szenarien

#### Szenario 1: Smart Home Kompromittierung
```
1. Angreifer im WLAN des Opfers
2. ARP Spoofing → Traffic-Umleitung
3. Smart Lock Befehle abfangen
4. Haustür aus der Ferne öffnen
```

#### Szenario 2: Firmware-Update-Manipulation
```
1. MITM bei Update-Check
2. Umleitung zu Angreifer-Server
3. Schädliche Firmware injizieren
4. Persistente Backdoor installieren
```

#### Szenario 3: Credential Theft
```
1. HTTP-Traffic abfangen
2. Login-Daten zu Cloud-Service extrahieren
3. Zugriff auf alle verbundenen Geräte
```

## 🛡️ Erkennungsmerkmale

### Netzwerk-Indikatoren

```bash
# ARP-Tabelle überprüfen
arp -a
# Duplikate oder schnelle Änderungen = verdächtig

# SSL-Zertifikatsfehler
# Unexpected certificate changes
# Self-signed certificates in production

# DNS-Anomalien
# Unerwartete IP-Adressen für bekannte Domains
```

### Verhaltensindikatoren

- Plötzliche SSL/TLS-Warnungen
- Umleitung zu Login-Seiten
- Unerwartete Zertifikatsänderungen
- Langsamere Verbindungsgeschwindigkeit
- Ungewöhnliche Latenz

## 🔒 Gegenmaßnahmen

### Präventiv

#### 1. Verschlüsselung erzwingen
```python
# Beispiel: MQTT mit TLS
mqtt_client.tls_set(
    ca_certs="/path/to/ca.crt",
    certfile="/path/to/client.crt",
    keyfile="/path/to/client.key",
    cert_reqs=ssl.CERT_REQUIRED,
    tls_version=ssl.PROTOCOL_TLSv1_2
)
```

#### 2. Certificate Pinning
```python
# Fest definierte Zertifikate
expected_cert_fingerprint = "AA:BB:CC:..."
if received_fingerprint != expected_cert_fingerprint:
    raise SecurityError("Certificate mismatch!")
```

#### 3. Mutual TLS (mTLS)
- Client und Server authentifizieren sich gegenseitig
- Verhindert Rogue-Server-Angriffe

#### 4. Netzwerk-Segmentierung
- Separate VLANs für IoT-Geräte
- Isolierung kritischer Geräte
- Firewall-Regeln zwischen Segmenten

#### 5. ARP-Spoofing-Schutz
```bash
# Statische ARP-Einträge (für kritische Hosts)
arp -s 192.168.1.1 aa:bb:cc:dd:ee:ff

# Dynamic ARP Inspection (auf Switches)
ip arp inspection vlan 10
```

### Detektiv

#### Network Monitoring
```bash
# Arpwatch - ARP-Änderungen überwachen
arpwatch -i eth0

# Wireshark Filter für MITM-Erkennung
arp.duplicate-address-detected || 
tcp.analysis.retransmission ||
ssl.handshake.type == 1
```

#### IDS-Regeln (Snort/Suricata)
```
alert tcp any any -> any any (msg:"Possible SSL MITM"; 
flow:established; ssl_state:client_hello; 
ssl_version:sslv3; sid:1000001;)
```

### Reaktiv

1. **Sofortige Isolation**: Verdächtige Geräte vom Netz trennen
2. **Credential-Reset**: Alle Passwörter ändern
3. **Forensische Analyse**: Traffic-Captures analysieren
4. **Firmware-Überprüfung**: Auf Manipulation prüfen

## 📊 Risikobewertung

| Aspekt | Bewertung |
|--------|-----------|
| **Häufigkeit** | ⭐⭐⭐⭐ Hoch |
| **Technische Komplexität** | ⭐⭐⭐ Mittel |
| **Erkennbarkeit** | ⭐⭐⭐ Mittel (ohne Tools schwer) |
| **Schadenspotential** | ⭐⭐⭐⭐⭐ Sehr hoch |
| **IoT-Relevanz** | ⭐⭐⭐⭐⭐ Kritisch |

## 📚 Referenzen und Quellen

1. Marlinspike, M. (2009). "New Tricks for Defeating SSL in Practice." *Black Hat DC*.
   https://www.blackhat.com/presentations/bh-dc-09/Marlinspike/BlackHat-DC-09-Marlinspike-Defeating-SSL.pdf

2. Vanhoef, M., & Piessens, F. (2017). "Key Reinstallation Attacks: Forcing Nonce Reuse in WPA2." *ACM CCS*.
   https://www.krackattacks.com/

3. OWASP. (2021). "Man-in-the-Middle Attack."
   https://owasp.org/www-community/attacks/Manipulator-in-the-middle_attack

4. Conti, M., et al. (2016). "A Survey on Security and Privacy Issues of Bitcoin." *IEEE Communications Surveys & Tutorials*.

5. Callegati, F., et al. (2009). "Man-in-the-Middle Attack to the HTTPS Protocol." *IEEE Security & Privacy*.
   DOI: 10.1109/MSP.2009.12

6. ENISA. (2020). "Good Practices for Security of Internet of Things in the context of Smart Manufacturing."
   https://www.enisa.europa.eu/publications/good-practices-for-security-of-iot

7. RFC 7525. (2015). "Recommendations for Secure Use of Transport Layer Security (TLS)."
   https://tools.ietf.org/html/rfc7525

8. Herzberg, A., & Jbara, A. (2008). "Security and identification indicators for browsers against spoofing and phishing attacks." *ACM Transactions on Internet Technology*.

## 🔗 Verwandte Bedrohungen

- [ARP Spoofing](03_arp_spoofing.md)
- [DNS Spoofing](04_dns_spoofing.md)
- [Packet Sniffing](05_packet_sniffing.md)
- [Session Hijacking](18_session_hijacking.md)
- [Weak Encryption](32_weak_encryption.md)
