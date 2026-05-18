# IoT-Bedrohungsarten: Übersicht

Diese Dokumentation enthält eine umfassende Aufstellung aller bekannten Bedrohungen für moderne IoT-Geräte, die im lokalen Netzwerk per LAN angeschlossen sind.

## 📑 Kategorisierung der Bedrohungen

### Netzwerk-basierte Bedrohungen

1. [**Network Scanning**](01_network_scanning.md) - Systematisches Scannen nach Geräten und offenen Ports
2. [**Man-in-the-Middle (MITM)**](02_mitm_attacks.md) - Abfangen und Manipulation der Kommunikation
3. [**ARP Spoofing/Poisoning**](03_arp_spoofing.md) - Manipulation der ARP-Tabellen im Netzwerk
4. [**DNS Spoofing**](04_dns_spoofing.md) - Umleitung von DNS-Anfragen
5. [**Packet Sniffing**](05_packet_sniffing.md) - Überwachung des Netzwerkverkehrs
6. [**VLAN Hopping**](06_vlan_hopping.md) - Unbefugter Zugriff auf andere VLANs

### Protokoll-spezifische Angriffe

7. [**MQTT Exploitation**](07_mqtt_exploitation.md) - Angriffe auf MQTT-Protokoll
8. [**CoAP Attacks**](08_coap_attacks.md) - Constrained Application Protocol Schwachstellen
9. [**UPnP Exploitation**](09_upnp_exploitation.md) - Universal Plug and Play Missbrauch
10. [**mDNS/Bonjour Spoofing**](10_mdns_spoofing.md) - Multicast DNS Manipulation
11. [**SNMP Exploitation**](11_snmp_exploitation.md) - Simple Network Management Protocol Angriffe

### Dienstverweigerung (DoS/DDoS)

12. [**Network Flooding**](12_network_flooding.md) - Überlastung durch massenhaften Traffic
13. [**Resource Exhaustion**](13_resource_exhaustion.md) - Erschöpfung von System-Ressourcen
14. [**Amplification Attacks**](14_amplification_attacks.md) - Verstärkungsangriffe
15. [**Slowloris Attacks**](15_slowloris.md) - Langsame HTTP-Verbindungen

### Authentifizierung & Zugriff

16. [**Default Credentials**](16_default_credentials.md) - Werkseitige Standard-Zugangsdaten
17. [**Brute Force Attacks**](17_brute_force.md) - Systematisches Durchprobieren von Passwörtern
18. [**Session Hijacking**](18_session_hijacking.md) - Übernahme aktiver Sessions
19. [**Authentication Bypass**](19_auth_bypass.md) - Umgehung von Authentifizierungsmechanismen

### Firmware & Software

20. [**Firmware Exploitation**](20_firmware_exploitation.md) - Ausnutzung von Firmware-Schwachstellen
21. [**Buffer Overflow**](21_buffer_overflow.md) - Speicherüberläufe
22. [**Command Injection**](22_command_injection.md) - Einschleusung von Systembefehlen
23. [**Code Injection**](23_code_injection.md) - Einschleusung von ausführbarem Code
24. [**Path Traversal**](24_path_traversal.md) - Unbefugter Dateisystemzugriff

### Web-Interface Angriffe

25. [**Cross-Site Scripting (XSS)**](25_xss.md) - Einschleusung von Skripten in Web-Interfaces
26. [**Cross-Site Request Forgery (CSRF)**](26_csrf.md) - Erzwungene ungewollte Aktionen
27. [**SQL Injection**](27_sql_injection.md) - Datenbank-Manipulation
28. [**Insecure Direct Object References**](28_idor.md) - Direkte Objekt-Referenzen

### Physische & Hardware-Angriffe

29. [**JTAG/UART Exploitation**](29_jtag_uart.md) - Debug-Interface Ausnutzung
30. [**Side-Channel Attacks**](30_side_channel.md) - Seitenkanalangriffe
31. [**Hardware Tampering**](31_hardware_tampering.md) - Physische Manipulation

### Kryptographie-Angriffe

32. [**Weak Encryption**](32_weak_encryption.md) - Schwache Verschlüsselung
33. [**Cryptographic Key Extraction**](33_key_extraction.md) - Extraktion kryptographischer Schlüssel
34. [**Downgrade Attacks**](34_downgrade_attacks.md) - Erzwingen schwächerer Protokolle

### Supply Chain & Update-Mechanismen

35. [**Malicious Firmware Updates**](35_malicious_updates.md) - Schädliche Firmware-Updates
36. [**Supply Chain Attacks**](36_supply_chain.md) - Kompromittierung der Lieferkette
37. [**Update Server Hijacking**](37_update_hijacking.md) - Übernahme von Update-Servern

### Datenschutz & Privatsphäre

38. [**Data Exfiltration**](38_data_exfiltration.md) - Unberechtigter Datenabfluss
39. [**Privacy Leakage**](39_privacy_leakage.md) - Preisgabe privater Informationen
40. [**Metadata Exposure**](40_metadata_exposure.md) - Offenlegung von Metadaten

### Botnet & Malware

41. [**Botnet Recruitment**](41_botnet.md) - Einbindung in Botnetze (Mirai, etc.)
42. [**Ransomware**](42_ransomware.md) - Erpressungssoftware
43. [**Cryptojacking**](43_cryptojacking.md) - Missbrauch für Kryptowährungs-Mining

### Advanced Persistent Threats

44. [**Backdoor Installation**](44_backdoors.md) - Installation von Hintertüren
45. [**Rootkit Deployment**](45_rootkits.md) - Installation von Rootkits
46. [**Lateral Movement**](46_lateral_movement.md) - Ausbreitung im Netzwerk

### Konfiguration & Missmanagement

47. [**Insecure Configuration**](47_insecure_config.md) - Unsichere Konfigurationen
48. [**Information Disclosure**](48_info_disclosure.md) - Ungewollte Informationspreisgabe
49. [**Missing Security Updates**](49_missing_updates.md) - Fehlende Sicherheitsupdates
50. [**Insecure APIs**](50_insecure_apis.md) - Unsichere Programmierschnittstellen

## 🎯 Verwendungshinweise

Jede Bedrohung ist in einem eigenen Dokument detailliert beschrieben mit:
- Historischem Hintergrund und Entdeckungszeitpunkt
- Technische Details zur Funktionsweise
- Betroffene Systeme und Protokolle
- Erkennungsmerkmale
- Gegenmaßnahmen
- Referenzen und Quellen

## 📊 Statistiken

- **Gesamt**: 50 dokumentierte Bedrohungsarten
- **Kategorien**: 12 Hauptkategorien
- **Schweregrade**: Von niedrig bis kritisch

## 🔗 Weiterführende Ressourcen

- [Gefahrenbewertung](../risk_assessment.md)
- [OWASP IoT Top 10](https://owasp.org/www-project-internet-of-things/)
- [NIST IoT Security](https://www.nist.gov/programs-projects/nist-cybersecurity-iot-program)
