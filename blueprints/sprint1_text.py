from flask import Blueprint, request, jsonify, render_template
from google.genai import Client
from google.genai.errors import ClientError
import os
import time

# Modules FilmIA
from ai_core.text_refiner import TextRefiner
from ai_core.story_memory import StoryMemory
from ai_core.quality_analyzer import QualityAnalyzer

# 🔹 Blueprint Sprint 1
sprint1 = Blueprint("sprint1", __name__)

# 🔐 Clé API Gemini
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise ValueError("La clé GEMINI_API_KEY n'est pas définie !")
client = Client(api_key=api_key)

# 🧠 Modèle texte Gemini
TEXT_MODEL = "gemini-2.5-flash-lite-preview-09-2025"

# ✅ Actions autorisées
ALLOWED_ACTIONS = ["chat", "idea", "scene", "rewrite", "correct"]

# 🔹 Sous-modèles FilmIA
text_refiner = TextRefiner()
story_memory = StoryMemory()
quality_analyzer = QualityAnalyzer()

# 🧠 Fonction pour construire le prompt Gemini
def build_prompt(action, user_text):
    prompts = {
        "chat": user_text,
        "idea": f"Donne une idée de film originale et créative : {user_text}",
        "scene": f"Écris une scène de film détaillée et cinématographique : {user_text}",
        "rewrite": f"Réécris ce texte de manière plus professionnelle : {user_text}",
        "correct": f"Corrige ce texte sans changer le sens : {user_text}"
    }
    return prompts.get(action, user_text)

# 🌐 Page HTML
@sprint1.route("/")
def index():
    return render_template("dashboard.html")

# 🤖 Endpoint /chat avec gestion automatique des 429
@sprint1.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.json
        if not data:
            return jsonify({"error": "Requête JSON invalide"}), 400

        action = data.get("action", "chat")
        user_message = data.get("message")
        if not user_message:
            return jsonify({"error": "Aucun message fourni"}), 400

        if action not in ALLOWED_ACTIONS:
            return jsonify({
                "error": "Action non supportée",
                "allowed_actions": ALLOWED_ACTIONS
            }), 400

        prompt = build_prompt(action, user_message)

        # 🔁 Retry automatique en cas de 429
        MAX_RETRIES = 3
        RETRY_DELAY = 2  # secondes
        gemini_text = ""
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                response = client.models.generate_content(model=TEXT_MODEL, contents=prompt)
                if hasattr(response, "candidates") and response.candidates:
                    candidate = response.candidates[0]
                    if hasattr(candidate, "content") and candidate.content.parts:
                        gemini_text = candidate.content.parts[0].text
                break  # succès, on sort de la boucle
            except ClientError as e:
                if "RESOURCE_EXHAUSTED" in str(e):
                    if attempt < MAX_RETRIES:
                        time.sleep(RETRY_DELAY)
                        continue  # retry
                    else:
                        return jsonify({"error": "Quota Gemini atteint. Réessaie plus tard."}), 429
                else:
                    return jsonify({"error": str(e)}), 500

        if not gemini_text:
            gemini_text = "[Gemini n'a rien renvoyé]"

        # 2️⃣ Raffinement FilmIA
        refined = text_refiner.refine_scene(
            gemini_text=gemini_text,
            scene_id="scene_auto",
            characters=["UNKNOWN"]
        )

        # 3️⃣ Analyse qualité
        score, suggestions = quality_analyzer.evaluate_scene(refined["text"])

        # 4️⃣ Sauvegarde mémoire
        story_memory.save_scene("scene_auto", refined["text"], ["UNKNOWN"])

        return jsonify({
            "action": action,
            "input": user_message,
            "gemini_text": gemini_text,
            "refined_text": refined["text"],
            "score": score,
            "suggestions": suggestions
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

