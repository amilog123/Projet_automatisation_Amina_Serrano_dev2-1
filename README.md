# Projet LangChain Agent

Agent intelligent basé sur LangChain avec 9 outils intégrés.

## Prérequis

- Python 3.10+
- Une clé API OpenAI
- Une clé API Tavily (gratuit sur tavily.com)

## Installation

1. Cloner le projet :
   git clone <url-du-repo>
   cd projet-automatisation

2. Créer et activer le venv :
   python3 -m venv venv
   source venv/bin/activate

3. Installer les dépendances :
   pip install -r requirements.txt

4. Configurer les clés API :
   cp .env.example .env
   # Éditer .env et renseigner :
   #   OPENAI_API_KEY   → votre clé OpenAI (platform.openai.com)
   #   TAVILY_API_KEY   → votre clé Tavily (tavily.com, gratuit)

5. Initialiser la base de données :
   python3 init_db.py

## Lancer le projet

### Terminal (menu interactif)
   python3 main.py

### Interface web (Streamlit)
   streamlit run app.py

### API REST (FastAPI)
   uvicorn api:app --reload
   # API disponible sur http://127.0.0.1:8000

## Outils disponibles

- A1 : Base de données SQLite (clients et produits)
- A2 : Cours boursiers réels via yfinance
- A3 : Recherche web via TavilySearch
- B1 : Calcul de portefeuille boursier
- B2 : Exécution de code Python (PythonREPLTool)
- C1 : Interface Streamlit
- C2 : Mémoire conversationnelle
- D1 : API REST FastAPI

## Structure du projet

- agent.py — Configuration de l'agent et des outils
- main.py — Menu interactif en terminal
- app.py — Interface web Streamlit
- api.py — API REST FastAPI
- init_db.py — Initialisation de la base de données
- tools/ — Dossier contenant tous les outils