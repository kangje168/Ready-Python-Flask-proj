# Flask Data Processing API

## Description du Projet

Ce projet est une API Flask de niveau production conçue pour simuler un système de traitement de données. Il met en œuvre une architecture modulaire, des pratiques de développement backend robustes et une infrastructure conteneurisée, ce qui en fait un excellent projet de démonstration pour les ingénieurs backend et les ingénieurs de données. L'API gère l'authentification des utilisateurs, la création et la gestion des tâches de traitement de données, et intègre des mécanismes de mise en cache pour optimiser les performances.

Ce projet est inspiré par les systèmes de production réels, mais ne contient aucun code propriétaire ou données sensibles. Il est conçu pour présenter des compétences en ingénierie backend, y compris la conception d'API, la gestion de bases de données, la mise en cache, l'authentification et le déploiement conteneurisé.

## Technologies Utilisées

*   **Python 3.10+**: Langage de programmation principal.
*   **Flask**: Micro-framework web pour la construction de l'API.
*   **SQLAlchemy (ORM)**: Toolkit SQL et Object-Relational Mapper pour interagir avec la base de données.
*   **PostgreSQL**: Base de données relationnelle robuste pour le stockage des données.
*   **Redis**: Base de données en mémoire utilisée pour la mise en cache des réponses de l'API.
*   **Flask-JWT-Extended**: Implémentation de l'authentification JSON Web Token (JWT) pour sécuriser les endpoints de l'API.
*   **Docker & Docker Compose**: Pour la conteneurisation de l'application et de ses services dépendants (PostgreSQL, Redis).
*   **Marshmallow**: Pour la sérialisation/désérialisation des objets Python et la validation des données.
*   **python-dotenv**: Pour la gestion des variables d'environnement.
*   **Flask-Migrate**: Pour gérer les migrations de base de données avec Alembic.

## Architecture

Le projet suit une architecture modulaire et en couches pour une meilleure maintenabilité et évolutivité :

*   **App Factory Pattern**: Permet la création flexible d'instances d'application Flask pour différents environnements (développement, test, production).
*   **Blueprints**: Utilisés pour organiser les routes de l'API en modules logiques (par exemple, `auth`, `data_processing`).
*   **Couche Service**: Sépare la logique métier des vues de l'API, garantissant que les contrôleurs restent légers et se concentrent sur la gestion des requêtes et des réponses.
*   **Modèles (Models)**: Définissent la structure de la base de données à l'aide de SQLAlchemy ORM.
*   **Schémas (Schemas)**: Utilisent Marshmallow pour la validation des entrées et la sérialisation des sorties de l'API.
*   **Gestion de la Configuration**: Séparation claire des configurations pour les environnements de développement et de production.
*   **Gestion des Erreurs**: Implémentation de gestionnaires d'erreurs pour les erreurs JWT et la validation des entrées.

## Structure du Projet

```
flask_data_processing_api/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models/
│   │   └── models.py
│   ├── schemas/
│   │   └── schemas.py
│   ├── services/
│   │   ├── auth_service.py
│   │   └── data_service.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── data_processing.py
│   └── utils/
├── migrations/
├── tests/
│   └── test_auth.py
├── run.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

## Instructions de Configuration et d'Exécution Locale

Suivez ces étapes pour configurer et exécuter le projet localement à l'aide de Docker Compose.

### Prérequis

Assurez-vous que Docker et Docker Compose sont installés sur votre machine.

### Étapes

1.  **Cloner le dépôt**:

    ```bash
    git clone https://github.com/your-username/flask-data-processing-api.git
    cd flask-data-processing-api
    ```

2.  **Créer le fichier d'environnement**:

    Copiez le fichier `.env.example` et renommez-le en `.env`. Vous pouvez modifier les valeurs si nécessaire, mais les valeurs par défaut devraient fonctionner pour un environnement de développement local.

    ```bash
    cp .env.example .env
    ```

3.  **Construire et démarrer les services Docker**:

    Cette commande construira l'image Docker de l'application Flask et démarrera les conteneurs pour l'application, PostgreSQL et Redis.

    ```bash
    docker-compose up --build -d
    ```

    Le drapeau `-d` exécute les conteneurs en arrière-plan.

4.  **Exécuter les migrations de base de données**:

    Une fois les conteneurs démarrés, vous devez initialiser la base de données et exécuter les migrations. Connectez-vous au conteneur de l'application Flask :

    ```bash
    docker-compose exec web flask db upgrade
    ```

    Si c'est la première fois, vous devrez peut-être initialiser les migrations :

    ```bash
    docker-compose exec web flask db init
    docker-compose exec web flask db migrate -m "Initial migration"
    docker-compose exec web flask db upgrade
    ```

5.  **Vérifier que l'application est en cours d'exécution**:

    L'API devrait être accessible sur `http://localhost:5000`.

## Exemples d'Endpoints API

Voici quelques exemples d'endpoints que vous pouvez tester avec un outil comme Postman ou `curl`.

### 1. Enregistrement d'un Utilisateur

*   **Endpoint**: `POST /api/auth/register`
*   **Corps de la requête (JSON)**:

    ```json
    {
        "username": "john_doe",
        "email": "john.doe@example.com",
        "password": "securepassword123"
    }
    ```
*   **Réponse (Succès)**:

    ```json
    {
        "message": "User registered successfully"
    }
    ```

### 2. Connexion d'un Utilisateur

*   **Endpoint**: `POST /api/auth/login`
*   **Corps de la requête (JSON)**:

    ```json
    {
        "username": "john_doe",
        "password": "securepassword123"
    }
    ```
*   **Réponse (Succès)**:

    ```json
    {
        "access_token": "eyJhbGciOiJIUzI1Ni..."
    }
    ```

    **Note**: Copiez ce `access_token` pour l'utiliser dans les requêtes authentifiées.

### 3. Créer une Tâche de Traitement de Données

*   **Endpoint**: `POST /api/data/tasks`
*   **En-têtes**: `Authorization: Bearer <your_access_token>`
*   **Corps de la requête (JSON)**:

    ```json
    {
        "task_name": "Process Customer Data Batch 1"
    }
    ```
*   **Réponse (Succès)**:

    ```json
    {
        "created_at": "2023-10-27T10:00:00.000000",
        "id": 1,
        "status": "pending",
        "task_name": "Process Customer Data Batch 1",
        "updated_at": "2023-10-27T10:00:00.000000",
        "user_id": 1
    }
    ```

### 4. Obtenir le Statut d'une Tâche

*   **Endpoint**: `GET /api/data/tasks/<task_id>` (par exemple, `/api/data/tasks/1`)
*   **En-têtes**: `Authorization: Bearer <your_access_token>`
*   **Réponse (Succès)**:

    ```json
    {
        "created_at": "2023-10-27T10:00:00.000000",
        "id": 1,
        "result": null,
        "status": "pending",
        "task_name": "Process Customer Data Batch 1"
    }
    ```

    **Note**: Cet endpoint utilise la mise en cache Redis. Les requêtes répétées pour le même `task_id` dans un court laps de temps peuvent être servies à partir du cache.

### 5. Lister toutes les Tâches de l'Utilisateur

*   **Endpoint**: `GET /api/data/tasks`
*   **En-têtes**: `Authorization: Bearer <your_access_token>`
*   **Réponse (Succès)**:

    ```json
    [
        {
            "created_at": "2023-10-27T10:00:00.000000",
            "id": 1,
            "status": "pending",
            "task_name": "Process Customer Data Batch 1",
            "updated_at": "2023-10-27T10:00:00.000000",
            "user_id": 1
        },
        {
            "created_at": "2023-10-27T10:05:00.000000",
            "id": 2,
            "status": "processing",
            "task_name": "Analyze Sales Data",
            "updated_at": "2023-10-27T10:05:00.000000",
            "user_id": 1
        }
    ]
    ```

## Exécution des Tests

Pour exécuter les tests unitaires, vous pouvez utiliser la commande suivante après avoir démarré les conteneurs et effectué les migrations :

```bash
docker-compose exec web python -m unittest tests/test_auth.py
```

## Arrêter et Nettoyer

Pour arrêter les conteneurs et supprimer les volumes de données (y compris les données PostgreSQL) :

```bash
docker-compose down -v
```

Pour arrêter les conteneurs sans supprimer les volumes de données :

```bash
docker-compose down
```

## Améliorations Futures Possibles

*   Intégration de Celery pour le traitement asynchrone des tâches de données.
*   Ajout de plus de tests unitaires et d'intégration.
*   Implémentation d'un système de journalisation plus sophistiqué.
*   Ajout de la validation des rôles et des permissions.
*   Documentation de l'API avec Swagger/OpenAPI.
