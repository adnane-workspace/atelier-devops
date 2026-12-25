# atelier-devops

API Flask de gestion de tâches en mémoire. Elle expose `/health` pour vérifier
son état et `/metrics` pour la collecte Prometheus.

## Équipe

| Étudiant | Responsabilité |
| --- | --- |
| A | Application, tests et dépôt Git |
| B | Conteneurs Docker |
| C | Pipeline CI |
| D | Infrastructure Terraform et déploiement |

Les noms de l’équipe et de ses membres restent à renseigner.

## Exécution locale

Avec Python 3.11 ou plus, depuis la racine du dépôt dans PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe app.py
```

Dans un second terminal, `curl.exe http://localhost:5000/health` doit renvoyer
`{"status":"ok"}`. La version P2 est destinée à un usage local durant le TP.
