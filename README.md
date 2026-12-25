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
.\.venv\Scripts\python.exe -m pytest --cov=app --cov-fail-under=70
.\.venv\Scripts\python.exe app.py
```

Dans un second terminal, `curl.exe http://127.0.0.1:5000/health` doit renvoyer
`{"status":"ok"}`. Le lanceur local écoute uniquement sur la boucle locale,
avec le débogage désactivé.

Flask lit `SECRET_KEY` dans l’environnement au démarrage. L’API actuelle
fonctionne sans session. Si la variable est absente ou vide, la signature
des sessions reste désactivée. Pour utiliser des sessions, injectez une clé
aléatoire et stable via le gestionnaire de secrets de l’environnement.

## Démarrage dans un conteneur Linux

Depuis le répertoire contenant `app.py`, démarrez le serveur WSGI dans
le conteneur Linux avec Python 3.11 ou plus :

```sh
gunicorn --workers 1 --bind 0.0.0.0:5000 app:app
```

Gunicorn importe l’application sans lancer le serveur de développement.
Un seul processus de travail évite de répartir les tâches en mémoire
entre plusieurs listes indépendantes.
