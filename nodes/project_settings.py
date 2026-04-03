class PonyProjectSettings:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "title": ("STRING", {"default": "pony_project", "multiline": False}),
                "filename_prefix": ("STRING", {"default": "pony", "multiline": False}),
                "width": ("INT", {"default": 1024, "min": 64, "max": 4096, "step": 64}),
                "height": ("INT", {"default": 1024, "min": 64, "max": 4096, "step": 64}),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff}),

            }
        }

    RETURN_TYPES = ("STRING", "STRING", "INT", "INT", "INT", "STRING")
    RETURN_NAMES = ("title", "filename_prefix", "width", "height", "seed", "settings_json")

    CATEGORY = "Pony Pipeline"
    FUNCTION = "get_settings"

    def get_settings(self, title, filename_prefix, width, height, seed):
        import json

        title = title.strip()
        filename_prefix = filename_prefix.strip()

        if not title:
            title = "pony_project"
        if not filename_prefix:
            filename_prefix = "pony"

        width = max(64, (width // 64) * 64)
        height = max(64, (height // 64) * 64)

        settings = {
            "title": title,
            "filename_prefix": filename_prefix,
            "width": width,
            "height": height,
            "seed": seed,
        }

        return (
            title,
            filename_prefix,
            width,
            height,
            seed,
            json.dumps(settings),
        )