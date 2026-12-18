# Security Log Analyzer

A Python-based security log analysis tool designed to parse Linux SSH authentication logs, analyze authentication events, identify suspicious IP addresses, and detect potential brute-force attacks.

## Project Overview

Security Log Analyzer automates the analysis of SSH authentication logs (`auth.log`) to help identify suspicious authentication activity.

The tool processes raw log entries, extracts relevant information, classifies events, performs statistical analysis, and generates structured JSON security reports.

## Features

- **Log Parsing:** Extracts timestamps, hostnames, services, PIDs, usernames, IP addresses, and ports.
- **Event Classification:** Identifies successful logins, failed attempts, invalid users, and closed connections.
- **Event Statistics:** Calculates authentication statistics and failure rates.
- **IP Analysis:** Identifies unique IP addresses and counts failed authentication attempts.
- **Risk Classification:** Assigns risk levels based on failed login attempts.
- **Brute-Force Detection:** Detects repeated failed authentication attempts within a 60-second window.
- **JSON Reporting:** Generates timestamped JSON reports containing analysis results and detection alerts.

## Technologies

- Python 3
- JSON
- pathlib
- datetime
- Linux SSH authentication logs

## Project Structure

```text
security-log-analyzer/
│
├── logs/
│   └── auth.log
│
├── reports/
│
├── main.py
├── log_reader.py
├── log_parser.py
├── event_analyzer.py
├── detection_engine.py
├── report_generator.py
│
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd security-log-analyzer
```

Run the application:

```bash
python main.py
```

## Example Output

The application generates a timestamped JSON report inside the `reports/` directory.

Example:

```json
{
  "event_statistics": {
    "total_events": 3,
    "failed_logins": 2,
    "successful_logins": 1,
    "failed_logins_rate": 66.67,
    "ips_with_failed_attempts": ["192.168.1.50"]
  },
  "detection_results": {
    "failed_attempts_by_ip": {
      "192.168.1.50": 2
    },
    "suspicious_ips": {
      "192.168.1.50": "NORMAL"
    },
    "brute_force_alerts": {}
  }
}
```

## Detection Logic

### IP Risk Classification

| Failed Attempts | Risk Level |
| --------------- | ---------- |
| 1–3             | NORMAL     |
| 4–5             | WARNING    |
| 6+              | SUSPICIOUS |

### Brute-Force Detection

The tool identifies potential brute-force activity when at least five failed authentication attempts from the same IP address occur within 60 seconds.

## Testing

The detection engine was tested using simulated authentication events to validate:

- Suspicious IP classification.
- Brute-force detection within a defined time window.
- Successful authentication scenarios without failed attempts.
- Failed login rate calculation when no failures are recorded.

## Future Improvements

- Support for additional Linux log formats.
- Configurable detection thresholds.
- Advanced detection rules.
- Command-line arguments.
- Automated testing with pytest.
- Enhanced security reporting.

## Author

Cybersecurity & Systems student interested in Security Operations, Incident Response, Systems Administration, and Network Security.
