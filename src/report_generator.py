"""
Report Generator
Erstellt Protokolle und Reports der Analysen
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict


class ReportGenerator:
    """Generiert Reports aus Analyseergebnissen"""
    
    def __init__(self, output_dir: str = "reports"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_report(self, config: Dict, results: Dict) -> str:
        """Generiert einen Report basierend auf den Ergebnissen"""
        report_format = config.get("report_format", "markdown")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        target_id = self._get_target_identifier(config["target"])
        
        if report_format == "markdown":
            filename = f"report_{target_id}_{timestamp}.md"
            report_path = self.output_dir / filename
            content = self._generate_markdown_report(config, results)
        elif report_format == "json":
            filename = f"report_{target_id}_{timestamp}.json"
            report_path = self.output_dir / filename
            content = json.dumps(results, indent=2, ensure_ascii=False)
        elif report_format == "html":
            filename = f"report_{target_id}_{timestamp}.html"
            report_path = self.output_dir / filename
            content = self._generate_html_report(config, results)
        else:
            raise ValueError(f"Unbekanntes Report-Format: {report_format}")
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return str(report_path)
    
    def _get_target_identifier(self, target: Dict) -> str:
        """Erstellt einen Identifier für das Zielgerät"""
        if target.get("ip"):
            return target["ip"].replace(".", "_")
        elif target.get("mac"):
            return target["mac"].replace(":", "")
        elif target.get("hostname"):
            return target["hostname"].replace(".", "_")
        return "unknown"
    
    def _generate_summary(self, results: Dict) -> str:
        """Erstellt eine Kurzzusammenfassung"""
        summary = results.get("summary", {})
        total = summary.get("total_threats", 0)
        critical = summary.get("critical_findings", 0)
        high = summary.get("high_findings", 0)
        medium = summary.get("medium_findings", 0)
        low = summary.get("low_findings", 0)
        
        total_findings = critical + high + medium + low
        
        if total_findings == 0:
            risk_level = "NIEDRIG ✓"
            summary_text = f"Keine signifikanten Schwachstellen gefunden. Das Gerät scheint gut geschützt zu sein."
        elif critical > 0:
            risk_level = "KRITISCH ⚠️"
            summary_text = f"ACHTUNG: {critical} kritische Schwachstelle(n) gefunden! Sofortiges Handeln erforderlich."
        elif high > 0:
            risk_level = "HOCH ⚠️"
            summary_text = f"{high} schwerwiegende Schwachstelle(n) identifiziert. Dringende Maßnahmen empfohlen."
        elif medium > 0:
            risk_level = "MITTEL ⚠"
            summary_text = f"{medium} mittelschwere Schwachstelle(n) gefunden. Maßnahmen sollten zeitnah ergriffen werden."
        else:
            risk_level = "NIEDRIG ℹ️"
            summary_text = f"Nur {low} geringfügige Schwachstelle(n) identifiziert."
        
        return f"""**Risikostufe**: {risk_level}

**Zusammenfassung**: {summary_text}

**Details**: Von {total} geprüften Bedrohungsarten wurden {total_findings} Schwachstellen identifiziert:
- 🔴 Kritisch: {critical}
- 🟠 Hoch: {high}
- 🟡 Mittel: {medium}
- 🟢 Niedrig: {low}
"""
    
    def _generate_markdown_report(self, config: Dict, results: Dict) -> str:
        """Generiert einen Markdown-Report"""
        target = config["target"]
        timestamp = datetime.fromisoformat(results["timestamp"])
        duration = results.get("duration_seconds", 0)
        
        # Header
        report = f"""# IoT Security Analysis Report

---

## Kurzzusammenfassung

{self._generate_summary(results)}

---

## Analyse-Informationen

**Datum**: {timestamp.strftime("%d.%m.%Y %H:%M:%S")}  
**Dauer**: {duration:.1f} Sekunden  
**Scan-Intensität**: {config.get('scan_intensity', 'standard')}

### Zielgerät

"""
        
        if target.get("ip"):
            report += f"- **IP-Adresse**: `{target['ip']}`\n"
        if target.get("mac"):
            report += f"- **MAC-Adresse**: `{target['mac']}`\n"
        if target.get("hostname"):
            report += f"- **Hostname**: `{target['hostname']}`\n"
        
        report += "\n---\n\n"
        
        # Gefundene Schwachstellen
        findings = results.get("findings", [])
        if findings:
            report += "## 🔍 Gefundene Schwachstellen\n\n"
            
            # Gruppiere nach Severity
            critical_findings = [f for f in findings if f["severity"] == "critical"]
            high_findings = [f for f in findings if f["severity"] == "high"]
            medium_findings = [f for f in findings if f["severity"] == "medium"]
            low_findings = [f for f in findings if f["severity"] == "low"]
            
            if critical_findings:
                report += "### 🔴 Kritische Schwachstellen\n\n"
                for finding in critical_findings:
                    report += self._format_finding_markdown(finding)
            
            if high_findings:
                report += "### 🟠 Hohe Schwachstellen\n\n"
                for finding in high_findings:
                    report += self._format_finding_markdown(finding)
            
            if medium_findings:
                report += "### 🟡 Mittlere Schwachstellen\n\n"
                for finding in medium_findings:
                    report += self._format_finding_markdown(finding)
            
            if low_findings:
                report += "### 🟢 Niedrige Schwachstellen\n\n"
                for finding in low_findings:
                    report += self._format_finding_markdown(finding)
        else:
            report += "## ✅ Keine Schwachstellen gefunden\n\n"
            report += "Die durchgeführte Analyse hat keine bekannten Schwachstellen identifiziert.\n\n"
        
        # Geprüfte Bedrohungen
        report += "---\n\n## 📋 Geprüfte Bedrohungsarten\n\n"
        for threat in results.get("threats_analyzed", []):
            status_icon = "✓" if threat["status"] == "completed" else "❌"
            report += f"- {status_icon} **{threat['name']}** (Risiko: {threat.get('risk', 'unknown')})\n"
            if threat.get("error"):
                report += f"  - Fehler: {threat['error']}\n"
        
        # Footer
        report += f"\n---\n\n## 📄 Report-Informationen\n\n"
        report += f"**Erstellt**: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}  \n"
        report += f"**Tool**: IoT Security Analyzer v1.0  \n"
        report += f"**Format**: Markdown  \n"
        
        report += "\n---\n\n"
        report += "*Dieser Report wurde automatisch generiert. Bitte überprüfen Sie alle Findings manuell.*\n"
        
        return report
    
    def _format_finding_markdown(self, finding: Dict) -> str:
        """Formatiert ein Finding für Markdown"""
        md = f"#### {finding['threat_name']}\n\n"
        md += f"**Beschreibung**: {finding.get('details', 'Keine Details verfügbar')}\n\n"
        
        if finding.get("evidence"):
            md += "**Nachweise**:\n"
            for evidence in finding["evidence"]:
                md += f"- {evidence}\n"
            md += "\n"
        
        if finding.get("recommendations"):
            md += "**Empfehlungen**:\n"
            for i, rec in enumerate(finding["recommendations"], 1):
                md += f"{i}. {rec}\n"
            md += "\n"
        
        md += "---\n\n"
        return md
    
    def _generate_html_report(self, config: Dict, results: Dict) -> str:
        """Generiert einen HTML-Report"""
        # Vereinfachte HTML-Version
        html = f"""<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IoT Security Analysis Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; margin: 20px; background-color: #f4f4f4; }}
        .container {{ max-width: 1000px; margin: auto; background: white; padding: 20px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; border-bottom: 3px solid #007bff; padding-bottom: 10px; }}
        h2 {{ color: #007bff; margin-top: 30px; }}
        .summary {{ background: #e9ecef; padding: 15px; border-left: 4px solid #007bff; margin: 20px 0; }}
        .critical {{ background: #f8d7da; border-left: 4px solid #dc3545; padding: 10px; margin: 10px 0; }}
        .high {{ background: #fff3cd; border-left: 4px solid #ffc107; padding: 10px; margin: 10px 0; }}
        .medium {{ background: #d1ecf1; border-left: 4px solid #17a2b8; padding: 10px; margin: 10px 0; }}
        .low {{ background: #d4edda; border-left: 4px solid #28a745; padding: 10px; margin: 10px 0; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #007bff; color: white; }}
        .footer {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #ddd; font-size: 0.9em; color: #666; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>IoT Security Analysis Report</h1>
        
        <div class="summary">
            <h2>Kurzzusammenfassung</h2>
            {self._generate_summary(results).replace('**', '<strong>').replace('**', '</strong>')}
        </div>
        
        <!-- Weitere HTML-Inhalte hier -->
        
        <div class="footer">
            <p>Erstellt: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}</p>
            <p>Tool: IoT Security Analyzer v1.0</p>
        </div>
    </div>
</body>
</html>
"""
        return html
