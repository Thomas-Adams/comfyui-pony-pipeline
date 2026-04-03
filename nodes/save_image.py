import os
import json
import numpy as np
from PIL import Image, PngImagePlugin


class PonySaveImage:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "filename_prefix": ("STRING", {"default": "pony"}),
                "title": ("STRING", {"default": "project"}),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff}),
                "slot_index": ("INT", {"default": 1, "min": 1, "max": 99}),
                "output_dir": ("STRING", {"default": "output/pony", "multiline": False}),
            },
            "optional": {},
            "hidden": {
                "prompt": "PROMPT",
                "extra_pnginfo": "EXTRA_PNGINFO",
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("save_info",)
    FUNCTION = "save_images"
    CATEGORY = "Pony Pipeline"
    OUTPUT_NODE = True

    def save_images(
        self,
        images,
        filename_prefix,
        title,
        seed,
        slot_index,
        output_dir,
        prompt=None,
        extra_pnginfo=None,
    ):
        os.makedirs(output_dir, exist_ok=True)

        safe_title = self._safe_name(title)
        safe_prefix = self._safe_name(filename_prefix)

        saved_files = []

        for idx, image in enumerate(images):
            arr = 255.0 * image.cpu().numpy()
            arr = np.clip(arr, 0, 255).astype(np.uint8)

            pil_img = Image.fromarray(arr)

            pnginfo = PngImagePlugin.PngInfo()
            if prompt is not None:
                pnginfo.add_text("prompt", json.dumps(prompt))
            if extra_pnginfo is not None:
                for k, v in extra_pnginfo.items():
                    try:
                        pnginfo.add_text(k, json.dumps(v))
                    except Exception:
                        pnginfo.add_text(k, str(v))

            filename = (
                f"{safe_prefix}_{safe_title}"
                f"_slot{slot_index:02d}"
                f"_seed{seed}"
                f"_{idx:02d}.png"
            )
            path = os.path.join(output_dir, filename)
            pil_img.save(path, pnginfo=pnginfo)
            saved_files.append(path)

        return ("; ".join(saved_files),)

    def _safe_name(self, value: str) -> str:
        value = (value or "").strip()
        if not value:
            return "untitled"
        bad = '<>:"/\\|?*'
        for ch in bad:
            value = value.replace(ch, "_")
        return value.replace(" ", "_")