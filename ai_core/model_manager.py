from ai_core.text_refiner import TextRefiner
from ai_core.story_memory import StoryMemory
from ai_core.quality_analyzer import QualityAnalyzer

class ModelManager:
    def __init__(self):
        self.refiner = TextRefiner()
        self.memory = StoryMemory()
        self.analyzer = QualityAnalyzer()

    def process_scene(self, gemini_text, scene_id, characters):
        refined = self.refiner.refine_scene(gemini_text, scene_id, characters)
        self.memory.save_scene(scene_id, refined["text"], characters)
        score, suggestions = self.analyzer.evaluate_scene(refined["text"])
        return {"text": refined["text"], "score": score, "suggestions": suggestions}

