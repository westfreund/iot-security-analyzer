# Default Credentials (Werkseitige Standard-Zugangsdaten)

## 📖 Übersicht

Default Credentials bezeichnen die vom Hersteller voreingestellten Benutzernamen und Passwörter, die oft nicht geändert werden und damit ein erhebliches Sicherheitsrisiko darstellen. Dies ist eine der häufigsten und einfachsten Angriffsvektoren gegen IoT-Geräte.

## 📅 Historischer Hintergrund

**Erstes Auftreten**: Seit den Anfängen vernetzter Geräte (1980er)  
**Große öffentliche Aufmerksamkeit**: 2016 durch Mirai-Botnet

### Chronologie

- **1980er-1990er**: Router und Switches mit bekannten Defaults (admin/admin, root/root)
- **2000er**: IP-Kameras und erste IoT-Geräte mit Standard-Passwörtern
- **2011**: Dokumentation von Default-Credentials in Online-Datenbanken
- **2016**: **Mirai-Botnet** - nutzte 61 bekannte Default-Credential-Kombinationen
  - Infizierte >600.000 Geräte
  - Größter DDoS-Angriff der Geschichte (1.2 Tbps auf Dyn DNS)
- **2017**: Reaper/IoTroop - Weiterentwicklung von Mirai
- **2019**: EU-Gesetzgebung fordert Verbot von Default-Passwörtern
- **2020**: UK IoT Security Law - verbietet universelle Default-Passwörter

## 🔍 Technische Details

### Häufigste Default-Kombinationen

```python
common_defaults = {
    # Klassiker
    "admin": ["admin", "password", "1234", ""],
    "root": ["root", "admin", "password", "toor", ""],
    "administrator": ["password", "admin", "1234"],
    
    # Hersteller-spezifisch
    "ubnt": ["ubnt"],  # Ubiquiti
    "support": ["support"],  # Viele Hersteller
    "service": ["service"],
    "666666": ["666666"],  # Viele chinesische Kameras
    "888888": ["888888"],
    
    # Gerätespezifisch
    "admin": ["smcadmin"],  # SMC Router
    "pi": ["raspberry"],  # Raspberry Pi default
    "root": ["realtek"],  # Realtek devices
}
```

### Mirai-Botnet Credential-Liste

Mirai verwendete diese 61 Kombinationen:

```text
root:xc3511
root:vizxv
root:admin
admin:admin
root:888888
root:xmhdipc
root:default
root:juantech
root:123456
root:54321
support:support
root:(empty)
admin:password
root:root
root:12345
user:user
admin:(empty)
root:pass
admin:admin1234
root:1111
admin:smcadmin
admin:1111
root:666666
root:password
root:1234
root:klv123
Administrator:admin
service:service
supervisor:supervisor
guest:guest
guest:12345
admin1:password
administrator:1234
666666:666666
888888:888888
ubnt:ubnt
root:klv1234
root:Zte521
root:hi3518
root:jvbzd
root:anko
root:zlxx.
root:7ujMko0vizxv
root:7ujMko0admin
root:system
root:ikwb
root:dreambox
root:user
root:realtek
root:00000000
admin:1111111
admin:1234
admin:12345
admin:54321
admin:123456
admin:7ujMko0admin
admin:1234
admin:pass
admin:meinsm
tech:tech
mother:fucker
```

### Gerätetypen mit bekannten Defaults

| Gerätetyp | Typische Credentials | Häufigkeit |
|-----------|---------------------|------------|
| IP-Kameras | admin:admin, admin:(leer), root:12345 | >70% |
| Router | admin:admin, admin:password | >60% |
| DVR/NVR | admin:12345, admin:(leer) | >80% |
| Smart Plugs | admin:admin | >50% |
| Industrial IoT | root:root, admin:admin | >65% |
| Drucker | admin:admin, admin:(leer) | >55% |

## ⚠️ Bedrohungsszenario

### Angriffskette

```mermaid
graph TD
    A[Network Scan] --> B[Device Discovery]
    B --> C[Service Identification]
    C --> D[Default Credential Test]
    D --> E{Success?}
    E -->|Yes| F[Full Device Access]
    E -->|No| G[Brute Force]
    F --> H[Lateral Movement]
    F --> I[Botnet Recruitment]
    F --> J[Data Exfiltration]
```

### Realwelt-Szenarien

#### Szenario 1: Mirai-Stil Botnet
```
1. Massiver Internet-Scan auf Ports 23, 2323 (Telnet)
2. Automatisiertes Testen von 61 Credential-Kombinationen
3. Erfolgreiche Anmeldung → Download von Malware
4. Gerät wird Teil eines DDoS-Botnet
```

#### Szenario 2: Gezielte Überwachung
```
1. Angreifer im lokalen Netzwerk
2. Zugriff auf IP-Kamera mit admin:admin
3. Live-Feed und Aufzeichnungen einsehbar
4. Privatsphäre komplett kompromittiert
```

#### Szenario 3: Ransomware-Angriff
```
1. Zugriff auf NAS mit default credentials
2. Verschlüsselung aller Daten
3. Lösegeldforderung
```

## 🛡️ Erkennungsmerkmale

### Geräte mit Default-Credentials identifizieren

```bash
# Nmap mit default-script
nmap --script http-default-accounts 192.168.1.0/24

# Hydra für Telnet/SSH
hydra -C /usr/share/wordlists/default-credentials.txt 192.168.1.100 telnet

# Metasploit Scanner
use auxiliary/scanner/http/default_credentials
set RHOSTS 192.168.1.0/24
run
```

### Log-Indikatoren

```
- Erfolgreiche Anmeldungen mit "admin"
- Multiple Login-Versuche mit typischen Defaults
- Anmeldungen von ungewöhnlichen IP-Adressen
- Zugriff auf Admin-Panels außerhalb regulärer Zeiten
```

## 🔒 Gegenmaßnahmen

### Präventiv

#### 1. Sofortige Passwortänderung
```bash
# Best Practice: Starke Passwörter
# Mindestens 12 Zeichen
# Mix aus Groß-, Kleinbuchstaben, Zahlen, Sonderzeichen
# Keine Wörterbuch-Wörter

# Beispiel für starkes Passwort-Generieren
openssl rand -base64 16
```

#### 2. Forced Password Change on First Login
```python
def first_login_check(user):
    if user.password_is_default():
        force_password_change_dialog()
        disable_access_until_changed()
```

#### 3. Account-Lockout nach Failed Attempts
```python
# Beispiel-Konfiguration
max_failed_attempts = 3
lockout_duration = 300  # 5 Minuten
alert_on_lockout = True
```

#### 4. Disable Default Accounts
```bash
# Deaktiviere oder entferne Default-Accounts
userdel admin
userdel guest
usermod -L root  # Lock root account
```

#### 5. Certificate-based Authentication
- Verwende SSH-Keys statt Passwörter
- Client-Zertifikate für Web-Interfaces
- Mutual TLS für API-Zugriffe

### Detektiv

#### Automatisierte Scans
```python
# Regelmäßige Überprüfung auf Default-Credentials
import requests

def check_default_creds(ip, port=80):
    default_combos = [
        ('admin', 'admin'),
        ('admin', ''),
        ('root', 'root'),
    ]
    
    for user, pwd in default_combos:
        try:
            r = requests.get(
                f'http://{ip}:{port}',
                auth=(user, pwd),
                timeout=5
            )
            if r.status_code == 200:
                alert(f"Default creds found: {ip} - {user}:{pwd}")
        except:
            pass
```

#### Network Monitoring
```bash
# Suricata-Regel für Default-Credential-Versuche
alert tcp any any -> $HOME_NET [23,22,80,443] (
    msg:"Possible default credential attempt";
    content:"admin";
    content:"admin";
    distance:0;
    within:100;
    classtype:attempted-admin;
    sid:1000002;
)
```

### Reaktiv

1. **Sofortiger Passwort-Reset**: Bei Verdacht alle Passwörter ändern
2. **Forensische Analyse**: Logs auf unbefugte Zugriffe prüfen
3. **Firmware-Update**: Neueste Security-Patches einspielen
4. **Netzwerk-Isolation**: Kompromittierte Geräte isolieren

## 📊 Risikobewertung

| Aspekt | Bewertung |
|--------|-----------|
| **Häufigkeit** | ⭐⭐⭐⭐⭐ Sehr hoch (>60% aller IoT-Geräte) |
| **Technische Komplexität** | ⭐ Sehr niedrig (keine Skills nötig) |
| **Erkennbarkeit** | ⭐⭐⭐⭐ Gut (bei Monitoring) |
| **Schadenspotential** | ⭐⭐⭐⭐⭐ Kritisch (vollständige Kompromittierung) |
| **Automatisierbarkeit** | ⭐⭐⭐⭐⭐ Vollständig automatisierbar |

**Gesamt-Risiko**: 🔴 **KRITISCH**

## 📚 Referenzen und Quellen

1. Antonakakis, M., et al. (2017). "Understanding the Mirai Botnet." *USENIX Security Symposium*.
   https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf

2. Krebs, B. (2016). "KrebsOnSecurity Hit With Record DDoS." *KrebsOnSecurity*.
   https://krebsonsecurity.com/2016/09/krebsonsecurity-hit-with-record-ddos/

3. UK Government. (2020). "Secure by Design: Improving the cyber security of consumer Internet of Things Report."
   https://www.gov.uk/government/publications/secure-by-design

4. OWASP. (2018). "OWASP IoT Top 10 2018 - I2: Weak, Guessable, or Hardcoded Passwords."
   https://owasp.org/www-pdf-archive/OWASP-IoT-Top-10-2018-final.pdf

5. NIST. (2020). "IoTSF IoT Security Compliance Framework."
   https://www.iotsecurityfoundation.org/

6. Default Password Database. https://cirt.net/passwords
   https://github.com/danielmiessler/SecLists/tree/master/Passwords/Default-Credentials

7. Kolias, C., et al. (2017). "DDoS in the IoT: Mirai and Other Botnets." *IEEE Computer Magazine*.
   DOI: 10.1109/MC.2017.201

8. EU Cyber Security Act. (2019). Regulation (EU) 2019/881.
   https://eur-lex.europa.eu/eli/reg/2019/881/oj

## 🔗 Verwandte Bedrohungen

- [Brute Force Attacks](17_brute_force.md)
- [Botnet Recruitment](41_botnet.md)
- [Authentication Bypass](19_auth_bypass.md)
- [Network Scanning](01_network_scanning.md)
