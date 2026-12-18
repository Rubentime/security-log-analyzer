
def detect_suspicious_ips(logs):
    address_ip = {}
    for event in logs:
        if event["Classification"] == "FAILED":
            if event["IP"] is None:
                continue
            ip = event["IP"]
            nbr = address_ip.get(ip, 0)
            address_ip[ip] = nbr+1
    print(address_ip)
    return address_ip

def classify_suspicious_ips(failed_attempts):
    classify = {}
    for cle, valeur in failed_attempts.items():
        if 1 <= valeur <= 3:
            niveau = "NORMAL"
        elif 4 <= valeur <= 5:
            niveau = "WARNING"
        elif valeur >= 6:
            niveau = "SUSPICIOUS"
        classify[cle] = niveau
    print(classify)
    return classify

def detect_brute_force(logs):
    timestamp_ip = {}
    alerts = {}
    for event in logs:
        if event["Classification"] != "FAILED":
            continue
        ip = event["IP"]
        if ip is None:
            continue
        timestamp = event["Timestamp"]
        timestamp_ip.setdefault(ip, []).append(timestamp)
    for ip,  timestamps in timestamp_ip.items():
        timestamps.sort()
        for i in range(len(timestamps)-4):
            debut = timestamps[i]
            fin = timestamps[i+4]
            difference = (fin - debut).total_seconds()
            if difference <= 60:
                alerts[ip] = {
                    "Classification": "BRUTE_FORCE_DETECTED",
                    "Failed_attempts": 5,
                    "Time_Window_seconds": difference
                }
                break
    return alerts

