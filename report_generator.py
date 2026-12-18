import json
from pathlib import Path
from datetime import datetime

def generate_report(event_stats, detection_results):
    report = {
        "event_statistics": event_stats,
        "detection_results": detection_results
    }

    return report

def save_report(report):
    dossier = Path("reports")
    dossier.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    fichier = dossier / f"security_report_{timestamp}.json"

    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False, default=str)
    print(f"Rapport sauvegardé: {fichier}")