class PonySlotPrompt:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "positive_base_prompt": ("STRING", {"default": "", "multiline": True}),
                "negative_base_prompt": ("STRING", {"default": "", "multiline": True}),
                "action_1": ("STRING", {"default": "", "multiline": True}),
                "action_2": ("STRING", {"default": "", "multiline": True}),
                "action_3": ("STRING", {"default": "", "multiline": True}),
                "action_4": ("STRING", {"default": "", "multiline": True}),
                "action_5": ("STRING", {"default": "", "multiline": True}),
                "action_6": ("STRING", {"default": "", "multiline": True}),
            }
        }

    RETURN_TYPES = (
        "STRING", "STRING",
        "STRING", "STRING",
        "STRING", "STRING",
        "STRING", "STRING",
        "STRING", "STRING",
        "STRING", "STRING",
        "INT",
    )

    RETURN_NAMES = (
        "positive_1", "negative_1",
        "positive_2", "negative_2",
        "positive_3", "negative_3",
        "positive_4", "negative_4",
        "positive_5", "negative_5",
        "positive_6", "negative_6",
        "active_count",
    )

    FUNCTION = "build_slot_prompts"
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

    def _slot_prompt(self, positive_base_prompt, negative_base_prompt, action):
        action = (action or "").strip()
        positive = self._clean_join(positive_base_prompt, action)
        negative = (negative_base_prompt or "").strip()
        return (positive, negative)

    def build_slot_prompts(
        self,
        positive_base_prompt,
        negative_base_prompt,
        action_1,
        action_2,
        action_3,
        action_4,
        action_5,
        action_6,
    ):
        slot_1 = self._slot_prompt(positive_base_prompt, negative_base_prompt, action_1)
        slot_2 = self._slot_prompt(positive_base_prompt, negative_base_prompt, action_2)
        slot_3 = self._slot_prompt(positive_base_prompt, negative_base_prompt, action_3)
        slot_4 = self._slot_prompt(positive_base_prompt, negative_base_prompt, action_4)
        slot_5 = self._slot_prompt(positive_base_prompt, negative_base_prompt, action_5)
        slot_6 = self._slot_prompt(positive_base_prompt, negative_base_prompt, action_6)

        active_count = sum(
            1 for action in [action_1, action_2, action_3, action_4, action_5, action_6]
            if (action or "").strip()
        )

        return (
            slot_1[0], slot_1[1],
            slot_2[0], slot_2[1],
            slot_3[0], slot_3[1],
            slot_4[0], slot_4[1],
            slot_5[0], slot_5[1],
            slot_6[0], slot_6[1],
            active_count,
        )