# Security Log Analyzer

Un outil Python permettant d'analyser des journaux d'authentification Linux afin de repérer des activités inhabituelles et de détecter certaines tentatives d'intrusion.

## Présentation

Ce projet consiste à développer un outil capable de lire et d'analyser des fichiers de logs d'authentification SSH.

L'objectif est de transformer des lignes de logs brutes en données exploitables : identifier les connexions réussies ou échouées, suivre les tentatives de connexion par adresse IP et repérer les comportements pouvant correspondre à une attaque par force brute.

Le projet m'a permis de travailler sur la lecture de fichiers, le traitement de données, l'analyse d'événements et la mise en place de premières règles de détection avec Python.

## Fonctionnalités

- Lecture de fichiers de logs d'authentification.
- Extraction des informations importantes : date, heure, service, utilisateur, adresse IP et événement.
- Classification des événements : connexion réussie, échec d'authentification, utilisateur inexistant, etc.
- Statistiques sur les événements analysés.
- Comptabilisation des tentatives échouées par adresse IP.
- Classification des adresses IP selon le nombre d'échecs.
- Détection de tentatives de force brute à partir d'une série d'échecs rapprochés.
- Génération d'un rapport au format JSON.

## Organisation du projet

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

Chaque module possède un rôle précis : lecture des fichiers, extraction des informations, analyse des événements, détection et génération des rapports.

## Prérequis

- Python 3
- Un fichier de logs d'authentification SSH au format attendu par le parseur.

Aucune bibliothèque externe n'est nécessaire pour cette première version.

## Lancement

Depuis le dossier du projet :

```bash
python main.py
```

Les résultats de l'analyse sont enregistrés automatiquement dans le dossier `reports/`, au format JSON.

## Règles de détection

Le projet utilise actuellement deux mécanismes simples :

**Classification des adresses IP**

| Nombre d'échecs | Niveau     |
| --------------- | ---------- |
| 1 à 3           | NORMAL     |
| 4 à 5           | WARNING    |
| 6 ou plus       | SUSPICIOUS |

**Détection de force brute**

Une alerte est générée lorsqu'au moins 5 tentatives de connexion échouées proviennent d'une même adresse IP sur une période de 60 secondes.

Ces seuils sont des règles de détection définies pour ce projet. Ils ne constituent pas, à eux seuls, une preuve d'activité malveillante.

## Tests réalisés

Plusieurs scénarios ont été testés avec des événements simulés :

- Plusieurs tentatives de connexion échouées provenant d'une même adresse IP.
- Des connexions réussies sans échec d'authentification.
- Des événements permettant de vérifier les statistiques et les classifications.

## Améliorations envisagées

- Prise en charge de formats de logs supplémentaires.
- Ajout de nouvelles règles de détection.
- Amélioration des rapports d'analyse.
- Mise en place de tests automatisés.
- Ajout d'une interface de consultation des résultats.
