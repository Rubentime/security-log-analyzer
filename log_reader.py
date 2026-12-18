def read_logs(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as fichier:
            result = []
            for ligne in fichier:
                result.append(ligne.strip())
            return result

    except FileNotFoundError:
        raise FileNotFoundError(f"Fichier introuvable : {file_path}")