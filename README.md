# 🎬 CineAI
## Plateforme intelligente de génération narrative assistée par Intelligence Artificielle

CineAI est une application web de génération de contenus cinématographiques basée sur l’intelligence artificielle.  
Développée en Python avec Flask et intégrant l’API Google Gemini, la plateforme propose un système structuré de création narrative enrichi par une couche d’intelligence locale dédiée au raffinage, à l’évaluation qualitative et à la mémorisation persistante des scènes générées.

Ce projet adopte une approche d’ingénierie logicielle avancée en orchestrant un modèle LLM externe avec des modules internes spécialisés, afin de produire un contenu narratif amélioré, structuré et évalué.

---

# 1. Contexte et Objectifs

L’objectif principal de CineAI est de concevoir une plateforme capable de :

- Générer du contenu narratif via un modèle de langage avancé (Gemini)
- Améliorer automatiquement la qualité stylistique des textes générés
- Évaluer la cohérence et la qualité narrative
- Conserver un historique structuré des scènes produites
- Proposer une architecture modulaire, maintenable et extensible

Contrairement aux applications classiques reposant uniquement sur un modèle LLM, CineAI introduit une couche de traitement intermédiaire permettant un contrôle et une amélioration du contenu généré.

---

# 2. Architecture Fonctionnelle

Le système repose sur un pipeline de traitement structuré :

Entrée utilisateur  
→ Construction dynamique du prompt  
→ Appel à l’API Gemini  
→ Raffinement du texte (FilmIA Core)  
→ Analyse qualitative  
→ Sauvegarde en mémoire persistante  
→ Retour de la réponse structurée  

Ce pipeline garantit que la réponse finale n’est pas une simple sortie brute du modèle, mais un contenu enrichi et évalué.

---

# 3. Architecture Technique

## 3.1 Environnement

- Python 3.12
- Flask (architecture modulaire via Blueprints)
- API REST
- Gestion des variables d’environnement
- Stockage local JSON

## 3.2 Intégration Gemini

- Modèle utilisé : gemini-2.5-flash-lite
- Gestion des erreurs API
- Mécanisme de retry automatique en cas d’erreur 429 (RESOURCE_EXHAUSTED)
- Sécurisation de la clé API via variable d’environnement

---

# 4. FilmIA Core – Couche d’Intelligence Locale

Le dossier `ai_core/` contient les modules responsables du traitement post-génération.

Modules principaux :

- text_refiner.py  
  Amélioration stylistique et structuration cinématographique du texte.

- quality_analyzer.py  
  Évaluation de la cohérence narrative et attribution d’un score qualitatif accompagné de suggestions.

- story_memory.py  
  Stockage persistant des scènes générées dans un fichier JSON.

- narrative_engine.py  
  Coordination logique de la génération narrative.

- scene_planner.py  
  Organisation et planification des scènes.

- dialogue_enhancer.py  
  Optimisation des dialogues pour renforcer le réalisme et la fluidité.

Cette séparation des responsabilités assure la maintenabilité et l’évolutivité du système.

---

# 5. Structure du Projet

cine_ai_app/
│
├── ai_core/ # Modules IA internes
├── blueprints/ # Routes Flask organisées par fonctionnalités
├── templates/ # Interface utilisateur HTML
├── databases/ # Stockage JSON persistant
├── logs/ # Journaux d'exécution et tests unitaires
├── utils/ # Fonctions utilitaires
├── config.py # Configuration générale
└── app.py # Point d’entrée principal
