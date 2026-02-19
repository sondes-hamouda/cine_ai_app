class DialogueEnhancer:
    def enhance(self, text):
        """
        Améliore les dialogues pour les rendre plus naturels et dramatiques
        """
        lines = text.split("\n")
        enhanced = []
        for l in lines:
            l = l.strip()
            if not l:
                continue
            enhanced.append(f"{l} [avec tension et émotion]")
        return "\n".join(enhanced)

