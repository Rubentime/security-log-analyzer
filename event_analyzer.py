from log_parser import dic_final

def analyze_events(logs):
    even_dico = {}
    total_events = len(logs)
    even_dico["total_events"] = total_events
    for valeur in logs:
        classe = valeur.get("Classification")
        if classe is not None:
            if classe == "SUCCESS":
                cle = "successful_logins"
            elif classe == "FAILED":
                cle = "failed_logins"
            elif classe == "INVALID_USER":
                cle = "invalid_users"
            elif classe == "UNKNOWN":
                cle = "unknown_events"
            elif classe == "CONNECTION_CLOSED":
                cle = "connection_closed"
            else:
                cle = "Classification inconnue"
            even_dico[cle] = even_dico.get(cle, 0) + 1
    ip_unique = set()
    users_unique = set()
    for valeurs in logs:
        ip_uniq = valeurs.get("IP")
        if ip_uniq is not None:
            ip_unique.add(ip_uniq)
        users_uniq = valeurs.get("User")
        if users_uniq is not None:
            users_unique.add(users_uniq)
    try:    
        failed_logins = even_dico["failed_logins"]
    except KeyError:
        failed_logins = 0
    totale_events = even_dico["total_events"]
    if totale_events >0:
        failed_login_rate = (failed_logins / totale_events)*100
    else:
        failed_login_rate = 0
    even_dico["failed_logins_rate"] = round(failed_login_rate, 2)
    ips_failed = set()
    for event in logs:
        if event["Classification"] == "FAILED":
            ip = event["IP"]
            if ip is not None:
                ips_failed.add(ip)
    even_dico["unique_ips"] = list(ip_unique)
    even_dico["unique_users"] = list(users_unique)
    even_dico["ips_with_failed_attempts"] = list(ips_failed)
    return even_dico
