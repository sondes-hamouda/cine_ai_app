import os

# Gemini API
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "votre_cle_api")

# Dossiers
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_DIR = os.path.join(BASE_DIR, "databases")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Modèles IA (si ajout futur)
TEXT_MODEL = "gemini-2.5-flash-lite-preview-09-2025"

