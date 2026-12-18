from pathlib import Path
from log_reader import read_logs
from datetime import datetime

def parse_log(line):
    logs = line.split()
    date = logs[0] + " " + logs[1]
    heure = logs[2]
    timestamp = datetime.strptime(
        f"{date} {heure} 2026",
        "%b %d %H:%M:%S %Y"
    )
    hostname = logs[3]
    servpid = logs[4].split("[")
    service = servpid[0]
    pid = servpid[1].replace("]:", "")
    event = logs[5] + " " + logs[6]
    if "invalid" in logs:
        id_rep = logs.index("invalid")
        user = logs[id_rep + 1] + " " + logs[id_rep + 2]
    else:
        user = logs[8]
    try:
        id_repere = logs.index("from")
        ip = logs[id_repere + 1]
    except ValueError:
        ip = None
        print("From non présent")
    try:
        id_port = logs.index("port")
        port = logs[id_port + 1]
    except ValueError:
        port = None
        print("Port non disponible")
    return {
        "Timestamp" : timestamp,
        "Date" : date,
        "Heure" : heure,
        "Hostname" : hostname,
        "Service" : service,
        "PID" : pid,
        "User" : user,
        "Event" : event,
        "IP" : ip,
        "Port" : port
    }

def classify_event(line):
    logs = line.split()
    event = logs[5] + " " + logs[6]
    if event == "Accepted password":
        return "SUCCESS"
    elif event == "Failed password":
        return "FAILED"
    elif event == "Invalid user":
        return "INVALID_USER"
    elif event == "Connection closed":
        return "CONNECTION_CLOSED"
    else:
        return "UNKNOWN"

def dic_final():
    evenement = []
    base_dir = Path(__file__).resolve().parent
    log_file = base_dir / "logs" / "auth.log"
    logs = read_logs(log_file)
    for line in logs:    
        resultat = parse_log(line)
        clasification = classify_event(line)
        resultat["Classification"] = clasification
        evenement.append(resultat)  
    print(evenement)  
    return evenement

