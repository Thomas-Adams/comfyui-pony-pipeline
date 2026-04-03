class PonyBasePrompt:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "style_positive": ("STRING", {"default": "", "multiline": True}),
                "style_negative": ("STRING", {"default": "", "multiline": True}),
                "positive_character": ("STRING", {"default": "", "multiline": True}),
                "positive_base": ("STRING", {"default": "", "multiline": True}),
                "negative_base": ("STRING", {"default": "", "multiline": True}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("positive_base_prompt", "negative_base_prompt")

    FUNCTION = "build_base_prompt"
    CATEGORY = "Pony Pipeline"

    @staticmethod
    def _clean_join(*parts):
        cleaned = []
        for part in parts:
            if part is None:
                continue
            part = str(part).strip()
            if part:
                cleaned.append(part)
        return ", ".join(cleaned)

    def build_base_prompt(
        self,
        style_positive,
        style_negative,
        positive_character,
        positive_base,
        negative_base,
    ):
        positive = self._clean_join(
            style_positive,
            positive_character,
            positive_base,
        )
        negative = self._clean_join(
            style_negative,
            negative_base,
        )
        return (positive, negative)