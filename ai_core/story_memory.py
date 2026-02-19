import json
import os

class StoryMemory:
    def __init__(self):
        self.path = "databases/story_memory.json"
        if os.path.exists(self.path):
            with open(self.path) as f:
                self.data = json.load(f)
        else:
            self.data = {"scenes": {}}

    def save_scene(self, scene_id, text, characters):
        self.data["scenes"][scene_id] = {"text": text, "characters": characters}
        self._save()

    def _save(self):
        with open(self.path, "w") as f:
            json.dump(self.data, f, indent=2)

