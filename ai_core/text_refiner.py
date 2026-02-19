from ai_core.story_memory import StoryMemory
from ai_core.quality_analyzer import QualityAnalyzer

class TextRefiner:
    def __init__(self):
        self.memory = StoryMemory()
        self.analyzer = QualityAnalyzer()

    def refine_scene(self, gemini_text, scene_id, characters):
        """
        Transforme le texte Gemini en scène cinématographique
        """
        text = self.correct_style(gemini_text)
        score, suggestions = self.analyzer.evaluate_scene(text)
        return {"text": text, "score": score, "suggestions": suggestions}

    def correct_style(self, text):
        """
        Réécrit le texte avec style cinéma
        """
        sentences = text.split(".")
        improved = []
        for s in sentences:
            s = s.strip()
            if not s:
                continue
            # Ajout d'ambiance et tension
            improved.append(f"{s}, dans une atmosphère tendue et cinématographique")
        return ". ".join(improved) + "."

