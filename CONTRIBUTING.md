# Beiträge zum Projekt

Vielen Dank für Ihr Interesse am IoT Security Analyzer! Beiträge sind herzlich willkommen.

## 🤝 Wie kann ich beitragen?

### 1. Issues melden

Gefunden:
- **Bugs**: Beschreiben Sie das Problem mit Reproduktionsschritten
- **Feature-Wünsche**: Beschreiben Sie die gewünschte Funktionalität
- **Dokumentations-Lücken**: Weisen Sie auf fehlende oder unklare Dokumentation hin

**Vorlage für Bug-Reports**:
```
**Beschreibung**: Kurze Beschreibung des Problems

**Schritte zur Reproduktion**:
1. Schritt 1
2. Schritt 2
3. ...

**Erwartetes Verhalten**: Was sollte passieren?

**Tatsächliches Verhalten**: Was passiert stattdessen?

**Umgebung**:
- OS: [z.B. macOS 12.0]
- Python-Version: [z.B. 3.9.7]
- Tool-Version: [z.B. 1.0.0]
```

### 2. Pull Requests

#### Vorbereitung
```bash
# Repository forken und klonen
git clone https://github.com/yourusername/IOT_HACKING.git
cd IOT_HACKING

# Branch für Feature/Fix erstellen
git checkout -b feature/neue-funktion
# oder
git checkout -b fix/bugfix-beschreibung
```

#### Entwicklung

1. **Code-Style**: Folgen Sie PEP 8
2. **Type-Hints**: Verwenden Sie Type-Hints wo möglich
3. **Dokumentation**: Docstrings für alle Funktionen/Klassen
4. **Tests**: Fügen Sie Tests für neue Features hinzu

**Beispiel**:
```python
def analyze_threat(target: str, config: Dict) -> Dict:
    """
    Analysiert eine spezifische Bedrohung.
    
    Args:
        target: IP-Adresse oder MAC-Adresse des Ziels
        config: Konfigurationsdictionary
        
    Returns:
        Dictionary mit Analyseergebnissen
        
    Raises:
        ValueError: Wenn target ungültig ist
    """
    pass
```

#### Commit-Messages

Verwenden Sie aussagekräftige Commit-Messages:
```
feat: Füge MQTT-Exploit-Detektor hinzu
fix: Korrigiere Timeout-Handling im Network Scanner
docs: Verbessere Installation-Anleitung
refactor: Vereinfache Report-Generierung
test: Füge Tests für ConfigManager hinzu
```

Präfixe:
- `feat`: Neue Features
- `fix`: Bug-Fixes
- `docs`: Dokumentationsänderungen
- `refactor`: Code-Refactoring
- `test`: Test-Erweiterungen
- `chore`: Wartungsarbeiten

#### Pull Request erstellen

```bash
# Änderungen committen
git add .
git commit -m "feat: Beschreibung der Änderung"

# Pushen
git push origin feature/neue-funktion
```

Dann auf GitHub:
1. Pull Request erstellen
2. Beschreibung ausfüllen:
   - Was wurde geändert?
   - Warum wurde es geändert?
   - Wie wurde es getestet?
3. Reviewers zuweisen (falls möglich)

**PR-Vorlage**:
```markdown
## Beschreibung
Kurze Beschreibung der Änderungen

## Art der Änderung
- [ ] Bug-Fix
- [ ] Neue Funktion
- [ ] Breaking Change
- [ ] Dokumentation

## Wie wurde getestet?
- [ ] Manuelle Tests
- [ ] Unit-Tests hinzugefügt
- [ ] Bestehende Tests laufen erfolgreich

## Checklist
- [ ] Code folgt dem Projekt-Style
- [ ] Dokumentation aktualisiert
- [ ] Tests hinzugefügt/aktualisiert
- [ ] Alle Tests bestehen
```

### 3. Neue Bedrohungs-Module

Um ein neues Bedrohungs-Modul hinzuzufügen:

1. **Datei erstellen**: `src/threats/neue_bedrohung.py`

```python
"""
Neue Bedrohung Detector
Beschreibung der Bedrohung
"""

from typing import Dict


class NeueBedrohungDetector:
    """Erkennt [Bedrohungsart]"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.target = config["target"]["ip"]
    
    def analyze(self) -> Dict:
        """Führt Analyse durch"""
        # Implementierung
        
        return {
            "vulnerable": bool,
            "severity": "critical|high|medium|low",
            "details": "Beschreibung",
            "evidence": ["Nachweis 1", "Nachweis 2"],
            "recommendations": ["Empfehlung 1", "Empfehlung 2"]
        }
```

2. **In ThreatAnalyzer registrieren**: `src/threat_analyzer.py`

```python
THREATS = {
    # ... bestehende Bedrohungen ...
    "neue_bedrohung": {
        "name": "Neue Bedrohung",
        "description": "Beschreibung",
        "risk": "high",
        "category": "kategorie",
        "class": NeueBedrohungDetector
    }
}
```

3. **Dokumentation erstellen**: `docs/threats/XX_neue_bedrohung.md`

Siehe bestehende Dateien als Vorlage.

### 4. Dokumentations-Beiträge

- **Rechtschreibung/Grammatik**: Korrekturen sind willkommen
- **Beispiele**: Zusätzliche Verwendungsbeispiele
- **Übersetzungen**: Andere Sprachen (Issue öffnen für Koordination)
- **Klarstellungen**: Verbesserung unklarer Abschnitte

## 📋 Coding-Standards

### Python-Style

- **PEP 8**: Befolgen Sie PEP 8-Richtlinien
- **Zeilenlänge**: Max. 100 Zeichen
- **Imports**: Alphabetisch sortiert, gruppiert
- **Docstrings**: Google-Style

### Naming Conventions

```python
# Klassen: PascalCase
class ThreatAnalyzer:
    pass

# Funktionen/Methoden: snake_case
def analyze_threat():
    pass

# Konstanten: UPPER_SNAKE_CASE
MAX_TIMEOUT = 300

# Private: _leading_underscore
def _internal_helper():
    pass
```

### Error-Handling

```python
# Spezifische Exceptions
try:
    result = risky_operation()
except ConnectionError as e:
    logger.error(f"Connection failed: {e}")
    raise
except ValueError as e:
    logger.warning(f"Invalid value: {e}")
    return None
```

## 🧪 Testing

### Tests ausführen

```bash
# Alle Tests
pytest

# Mit Coverage
pytest --cov=src

# Spezifischer Test
pytest tests/test_config_manager.py
```

### Tests schreiben

```python
# tests/test_neue_funktion.py
import pytest
from src.neue_funktion import funktion


def test_funktion_erfolg():
    """Test für erfolgreichen Fall"""
    result = funktion("valid_input")
    assert result == expected_output


def test_funktion_fehler():
    """Test für Fehlerfall"""
    with pytest.raises(ValueError):
        funktion("invalid_input")
```

## 📝 Dokumentations-Standards

### Markdown

- Überschriften hierarchisch (# ## ### ...)
- Code-Blöcke mit Sprache: ```python
- Listen konsistent einrücken
- Links funktionsfähig halten

### Docstrings

```python
def complex_function(param1: str, param2: int = 0) -> Dict:
    """
    Kurze Beschreibung in einem Satz.
    
    Längere Beschreibung mit mehr Details über die Funktionsweise,
    edge cases und wichtige Hinweise.
    
    Args:
        param1: Beschreibung von Parameter 1
        param2: Beschreibung von Parameter 2 (default: 0)
        
    Returns:
        Dictionary mit folgenden Keys:
        - 'key1': Beschreibung
        - 'key2': Beschreibung
        
    Raises:
        ValueError: Wenn param1 leer ist
        ConnectionError: Wenn Verbindung fehlschlägt
        
    Example:
        >>> result = complex_function("test", 42)
        >>> result['key1']
        'value'
    """
    pass
```

## 🔄 Review-Prozess

1. **Automatische Checks**: GitHub Actions führen Tests aus
2. **Code Review**: Maintainer prüfen Code
3. **Änderungswünsche**: Diskussion in PR-Kommentaren
4. **Überarbeitung**: Falls nötig, Änderungen vornehmen
5. **Merge**: Nach Approval wird gemerged

## 🎯 Prioritäten

### Hoch
- Bug-Fixes (insbesondere Security-Bugs)
- Kritische Dokumentations-Lücken
- Performance-Probleme

### Mittel
- Neue Bedrohungs-Module
- Feature-Erweiterungen
- Test-Coverage-Verbesserungen

### Niedrig
- Code-Refactoring
- Styling-Änderungen
- Nicht-kritische Dokumentation

## 🚫 Was wird nicht akzeptiert

- Code ohne Tests
- Unkommentierter komplexer Code
- Nicht-dokumentierte API-Änderungen
- Breaking Changes ohne Migration-Pfad
- Plagiierter Code
- Malicious Code
- Code, der gegen die Lizenz verstößt

## ❓ Fragen?

- **Issues**: Für allgemeine Fragen
- **Discussions**: Für Diskussionen über Features
- **Security**: Siehe SECURITY.md für Security-Issues

## 📜 Code of Conduct

- Seien Sie respektvoll
- Konstruktive Kritik
- Keine Diskriminierung
- Fokus auf technische Inhalte
- Hilfsbereitschaft gegenüber Neulingen

## 🙏 Danke!

Vielen Dank, dass Sie zum Projekt beitragen möchten. Jeder Beitrag, ob groß oder klein, ist wertvoll!
