import random
import comfy.samplers
from nodes import EmptyLatentImage, KSampler, VAEDecode


class PonyGenerate:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "model": ("MODEL",),
                "positive": ("CONDITIONING",),
                "negative": ("CONDITIONING",),
                "vae": ("VAE",),

                "width": (
                    "INT",
                    {"default": 1024, "min": 64, "max": 4096, "step": 64},
                ),
                "height": (
                    "INT",
                    {"default": 1024, "min": 64, "max": 4096, "step": 64},
                ),
                "batch_size": (
                    "INT",
                    {"default": 1, "min": 1, "max": 64, "step": 1},
                ),
                "seed": (
                    "INT",
                    {
                        "default": 0,
                        "min": 0,
                        "max": 0xffffffffffffffff,
                        "control_after_generate": True,
                    },
                ),
                "seed_mode": (["FIXED", "RANDOMIZE"],),
                "steps": (
                    "INT",
                    {"default": 30, "min": 1, "max": 200, "step": 1},
                ),
                "cfg": (
                    "FLOAT",
                    {"default": 7.0, "min": 0.0, "max": 100.0, "step": 0.1},
                ),
                "sampler_name": (comfy.samplers.KSampler.SAMPLERS,),
                "scheduler": (comfy.samplers.KSampler.SCHEDULERS,),
                "denoise": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.01},
                ),
            }
        }

    RETURN_TYPES = ("LATENT", "IMAGE", "STRING", "INT")
    RETURN_NAMES = ("latent", "image", "generation_info", "used_seed")

    FUNCTION = "generate"
    CATEGORY = "Pony Pipeline"

    @classmethod
    def IS_CHANGED(cls, **kwargs):
        if kwargs.get("seed_mode") == "RANDOMIZE":
            return float("nan")
        return None

    def generate(
        self,
        model,
        positive,
        negative,
        vae,
        width,
        height,
        batch_size,
        seed,
        seed_mode,
        steps,
        cfg,
        sampler_name,
        scheduler,
        denoise,
    ):
        width = max(64, (width // 64) * 64)
        height = max(64, (height // 64) * 64)

        if seed_mode == "RANDOMIZE":
            used_seed = random.randint(0, 0xffffffffffffffff)
        else:
            used_seed = seed

        empty_latent_node = EmptyLatentImage()
        ksampler_node = KSampler()
        vae_decode_node = VAEDecode()

        latent = empty_latent_node.generate(width, height, batch_size=batch_size)[0]

        sampled_latent = ksampler_node.sample(
            model=model,
            seed=used_seed,
            steps=steps,
            cfg=cfg,
            sampler_name=sampler_name,
            scheduler=scheduler,
            positive=positive,
            negative=negative,
            latent_image=latent,
            denoise=denoise,
        )[0]

        image = vae_decode_node.decode(vae, sampled_latent)[0]

        generation_info = (
            f"seed={used_seed} | "
            f"size={width}x{height} | "
            f"batch_size={batch_size} | "
            f"steps={steps} | "
            f"cfg={cfg} | "
            f"sampler={sampler_name} | "
            f"scheduler={scheduler} | "
            f"denoise={denoise}"
        )

        return (sampled_latent, image, generation_info, used_seed)