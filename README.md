# Travel Planner API

Travel Planner API est une API backend développée avec **FastAPI**.  
Elle permet à un utilisateur de créer un compte, de se connecter avec un token JWT, puis de générer un plan de voyage à partir d’une ville.

Pour chaque ville, l’API retourne :

- la météo actuelle via OpenWeatherMap ;
- trois activités depuis une base MySQL ;
- des activités génériques si la ville n’existe pas en base ;
- un score de recommandation de voyage ;
- une phrase de conseil basée sur la météo.

---

## Fonctionnalités

- Création d’un utilisateur
- Vérification de l’unicité de l’email
- Hachage sécurisé du mot de passe
- Connexion utilisateur
- Authentification avec JWT
- Protection des routes privées
- Récupération de la météo actuelle
- Récupération des activités depuis MySQL
- Score de recommandation basé sur la météo
- Documentation interactive avec Swagger

---

## Technologies utilisées

- Python
- FastAPI
- Uvicorn
- MySQL / MariaDB
- SQLAlchemy
- PyMySQL
- Pydantic
- Passlib / bcrypt
- python-jose
- OpenWeatherMap API
- httpx
- XAMPP
- DBeaver

---

## Structure du projet

```txt
travel_planner_api/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   └── activity.py
│   │
│   ├── schemas/
│   │   ├── user.py
│   │   ├── auth.py
│   │   └── plan.py
│   │
│   ├── routers/
│   │   ├── users.py
│   │   ├── auth.py
│   │   ├── protected.py
│   │   └── plan.py
│   │
│   └── services/
│       ├── auth_service.py
│       ├── user_auth_service.py
│       ├── weather_service.py
│       ├── activity_service.py
│       ├── recommendation_service.py
│       └── plan_service.py
├── sql/
│   └── insert_activities.sql│
├── tests/
│   ├── test_database.py
│   ├── test_sqlalchemy.py
│   ├── test_create_tables.py
│   ├── test_weather.py
│   └── test_activities.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md