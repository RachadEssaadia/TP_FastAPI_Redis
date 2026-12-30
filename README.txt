# TP FastAPI + Redis

## Démarrage (Windows PowerShell)
1. Démarrer le conteneur Redis du TP s'il est arrêté :
   `docker start redis_tp`
2. Activer l'environnement virtuel dans ce dossier :
   `.\.venv\Scripts\Activate.ps1`
3. Installer les dépendances :
   `python -m pip install -r requirements.txt`
4. Lancer l'API :
   `python -m uvicorn main:app --reload`
5. Ouvrir `http://127.0.0.1:8000` ou `http://127.0.0.1:8000/docs`.

Dans un second terminal (même dossier, environnement activé), lancer :
`python verifier.py`

Redis est configuré sur le port hôte 6380 car le port 6379 est déjà utilisé par un autre conteneur.
Le vérificateur utilise la base Redis 15 pour isoler ses tests.
Le TP fourni utilise SQLite dans `base.py`. Neon/Vercel ne font pas partie des exercices originaux ; on terminera d'abord les exercices demandés.
