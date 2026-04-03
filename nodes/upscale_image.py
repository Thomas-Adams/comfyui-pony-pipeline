import importlib
import folder_paths


class PonyUpscaleImage:
    @classmethod
    def INPUT_TYPES(cls):
        upscale_models = ["None"] + folder_paths.get_filename_list("upscale_models")
        return {
            "required": {
                "image": ("IMAGE",),
                "upscale_model": (upscale_models, {"default": "None"}),
            }
        }

    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("image", "upscale_info")
    FUNCTION = "upscale"
    CATEGORY = "Pony Pipeline"

    def upscale(self, image, upscale_model):
        if upscale_model == "None":
            return (image, "upscale=disabled")

        # comfy_extras path in current ComfyUI
        mod = importlib.import_module("comfy_extras.nodes_upscale_model")
        UpscaleModelLoader = getattr(mod, "UpscaleModelLoader")
        ImageUpscaleWithModel = getattr(mod, "ImageUpscaleWithModel")

        loader = UpscaleModelLoader()
        upscaler = ImageUpscaleWithModel()

        model = loader.load_model(upscale_model)[0]
        upscaled = upscaler.upscale(upscale_model=model, image=image)[0]

        return (upscaled, f"upscale_model={upscale_model}")