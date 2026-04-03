import folder_paths
import folder_paths
from nodes import CheckpointLoaderSimple, LoraLoader


class PonyModelStack:
    @classmethod
    def INPUT_TYPES(cls):
        lora_files = ["None"] + folder_paths.get_filename_list("loras")
        ckpt_files = folder_paths.get_filename_list("checkpoints")

        required = {
            "checkpoint_name": (ckpt_files,),
        }

        # add 10 lora slots dynamically
        for i in range(1, 11):
            required[f"lora_{i}"] = (lora_files, {"default": "None"})
            required[f"lora_{i}_strength_model"] = (
                "FLOAT",
                {
                    "default": 1.0,
                    "min": -10.0,
                    "max": 10.0,
                    "step": 0.05,
                },
            )
            required[f"lora_{i}_strength_clip"] = (
                "FLOAT",
                {
                    "default": 1.0,
                    "min": -10.0,
                    "max": 10.0,
                    "step": 0.05,
                },
            )

        return {"required": required}

    RETURN_TYPES = ("MODEL", "CLIP", "VAE", "STRING")
    RETURN_NAMES = ("model", "clip", "vae", "stack_info")

    FUNCTION = "load_model_stack"
    CATEGORY = "Pony Pipeline"

    def load_model_stack(self, checkpoint_name, **kwargs):
        checkpoint_loader = CheckpointLoaderSimple()
        lora_loader = LoraLoader()

        model, clip, vae = checkpoint_loader.load_checkpoint(checkpoint_name)

        applied_loras = []

        for i in range(1, 11):
            lora_name = kwargs.get(f"lora_{i}", "None")
            strength_model = kwargs.get(f"lora_{i}_strength_model", 1.0)
            strength_clip = kwargs.get(f"lora_{i}_strength_clip", 1.0)

            if lora_name and lora_name != "None":
                model, clip = lora_loader.load_lora(
                    model,
                    clip,
                    lora_name,
                    strength_model,
                    strength_clip,
                )
                applied_loras.append(
                    f"{i}: {lora_name} "
                    f"(model={strength_model}, clip={strength_clip})"
                )

        stack_info = f"checkpoint={checkpoint_name}"
        if applied_loras:
            stack_info += " | loras=" + "; ".join(applied_loras)
        else:
            stack_info += " | loras=none"

        return (model, clip, vae, stack_info)