class ScenePlanner:
    def plan_scenes(self, ideas, acts=3):
        """
        Transforme les idées en scènes structurées
        """
        scenes = []
        for i, idea in enumerate(ideas):
            scenes.append({
                "scene_id": f"scene_{i+1}",
                "act": (i % acts) + 1,
                "description": idea
            })
        return scenes

