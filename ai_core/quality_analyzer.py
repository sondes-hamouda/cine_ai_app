class QualityAnalyzer:
    def evaluate_scene(self, text):
        length = len(text.split())
        score = min(max(length / 40, 1), 10)
        suggestions = []
        if score < 5:
            suggestions.append("Ajouter tension dramatique")
        if length < 40:
            suggestions.append("Scène trop courte")
        return score, suggestions

