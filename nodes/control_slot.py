import folder_paths
from nodes import CLIPTextEncode, ControlNetLoader, ControlNetApplyAdvanced


class PonyControlSlot:
    PRESETS = [
        "NONE",
        "CANNY",
        "OPENPOSE",
        "MIDAS",
        "CANNY_MIDAS",
        "OPENPOSE_MIDAS",
        "MIDAS_CANNY",
        "OPENPOSE_CANNY_MIDAS",
    ]

    @classmethod
    def INPUT_TYPES(cls):
        controlnet_files = ["None"] + folder_paths.get_filename_list("controlnet")

        return {
            "required": {
                "clip": ("CLIP",),
                "vae": ("VAE",),
                "positive_text": ("STRING", {"default": "", "multiline": True}),
                "negative_text": ("STRING", {"default": "", "multiline": True}),
                "preset": (cls.PRESETS,),

                "canny_controlnet": (controlnet_files, {"default": "None"}),
                "openpose_controlnet": (controlnet_files, {"default": "None"}),
                "midas_controlnet": (controlnet_files, {"default": "None"}),

                "canny_strength": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.0, "max": 10.0, "step": 0.01},
                ),
                "openpose_strength": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.0, "max": 10.0, "step": 0.01},
                ),
                "midas_strength": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.0, "max": 10.0, "step": 0.01},
                ),

                "canny_start": (
                    "FLOAT",
                    {"default": 0.0, "min": 0.0, "max": 1.0, "step": 0.001},
                ),
                "canny_end": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.001},
                ),
                "openpose_start": (
                    "FLOAT",
                    {"default": 0.0, "min": 0.0, "max": 1.0, "step": 0.001},
                ),
                "openpose_end": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.001},
                ),
                "midas_start": (
                    "FLOAT",
                    {"default": 0.0, "min": 0.0, "max": 1.0, "step": 0.001},
                ),
                "midas_end": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.001},
                ),
            },
            "optional": {
                "canny_image": ("IMAGE",),
                "openpose_image": ("IMAGE",),
                "midas_image": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("CONDITIONING", "CONDITIONING", "STRING")
    RETURN_NAMES = ("positive", "negative", "control_info")
    FUNCTION = "build_conditioning"
    CATEGORY = "Pony Pipeline"

    def _preset_order(self, preset):
        mapping = {
            "NONE": [],
            "CANNY": ["canny"],
            "OPENPOSE": ["openpose"],
            "MIDAS": ["midas"],
            "CANNY_MIDAS": ["canny", "midas"],
            "OPENPOSE_MIDAS": ["openpose", "midas"],
            "MIDAS_CANNY": ["midas", "canny"],
            "OPENPOSE_CANNY_MIDAS": ["openpose", "canny", "midas"],
        }
        return mapping.get(preset, [])

    def _get_cfg(self, kind, kwargs):
        return {
            "controlnet": kwargs.get(f"{kind}_controlnet", "None"),
            "image": kwargs.get(f"{kind}_image", None),
            "strength": kwargs.get(f"{kind}_strength", 1.0),
            "start": kwargs.get(f"{kind}_start", 0.0),
            "end": kwargs.get(f"{kind}_end", 1.0),
        }

    def build_conditioning(self, clip, vae, positive_text, negative_text, preset, **kwargs):
        encoder = CLIPTextEncode()
        loader = ControlNetLoader()
        applier = ControlNetApplyAdvanced()

        positive = encoder.encode(clip, positive_text)[0]
        negative = encoder.encode(clip, negative_text)[0]

        applied = []

        for kind in self._preset_order(preset):
            cfg = self._get_cfg(kind, kwargs)

            if cfg["image"] is None:
                continue
            if cfg["controlnet"] is None or cfg["controlnet"] == "None":
                continue
            if float(cfg["strength"]) == 0.0:
                continue

            control_net = loader.load_controlnet(cfg["controlnet"])[0]

            positive, negative = applier.apply_controlnet(
                positive,
                negative,
                control_net,
                cfg["image"],
                cfg["strength"],
                cfg["start"],
                cfg["end"],
                vae=vae,
            )

            applied.append(
                f"{kind}:{cfg['controlnet']} "
                f"(strength={cfg['strength']}, start={cfg['start']}, end={cfg['end']})"
            )

        info = f"preset={preset}"
        if applied:
            info += " | " + " -> ".join(applied)
        else:
            info += " | no active controls"

        return (positive, negative, info)