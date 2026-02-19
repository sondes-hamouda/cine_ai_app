class NarrativeEngine:
    def check_coherence(self, scenes):
        """
        Vérifie cohérence des personnages, arcs, et continuité
        """
        issues = []
        character_appearances = {}
        for scene in scenes:
            for c in scene.get("characters", []):
                if c not in character_appearances:
                    character_appearances[c] = []
                character_appearances[c].append(scene["scene_id"])
        # Détecte incohérences simples
        for c, ids in character_appearances.items():
            if len(ids) < 2:
                issues.append(f"{c} apparaît trop peu")
        return issues

