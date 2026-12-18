
from log_parser import dic_final
from event_analyzer import analyze_events
from detection_engine import (
    detect_suspicious_ips,
    classify_suspicious_ips,
    detect_brute_force
)
from report_generator import generate_report, save_report

def main():
    logs = dic_final()

    event_stats = analyze_events(logs)

    failed_attempts = detect_suspicious_ips(logs)
    suspicious_ips = classify_suspicious_ips(failed_attempts)

    brute_force_alerts = detect_brute_force(logs)

    detection_results = {
        "failed_attempts_by_ip": failed_attempts,
        "suspicious_ips": suspicious_ips,
        "brute_force_alerts": brute_force_alerts
    }

    report = generate_report(event_stats, detection_results)

    save_report(report)

if __name__ == "__main__":
    main()