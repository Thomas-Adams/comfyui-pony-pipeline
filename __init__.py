from .nodes.project_settings import PonyProjectSettings
from .nodes.model_stack import PonyModelStack
from .nodes.base_prompt import PonyBasePrompt
from .nodes.slot_prompt import PonySlotPrompt
from .nodes.control_slot import PonyControlSlot
from .nodes.generate import PonyGenerate
from .nodes.upscale_image import PonyUpscaleImage
from .nodes.save_image import PonySaveImage

NODE_CLASS_MAPPINGS = {
    "PonyProjectSettings": PonyProjectSettings,
    "PonyModelStack": PonyModelStack,
    "PonyBasePrompt": PonyBasePrompt,
    "PonySlotPrompt": PonySlotPrompt,
    "PonyControlSlot": PonyControlSlot,
    "PonyGenerate": PonyGenerate,
    "PonyUpscaleImage": PonyUpscaleImage,
    "PonySaveImage": PonySaveImage,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PonyProjectSettings": "Pony Project Settings",
    "PonyModelStack": "Pony Model Stack",
    "PonyBasePrompt": "Pony Base Prompt",
    "PonySlotPrompt": "Pony Slot Prompt",
    "PonyControlSlot": "Pony Control Slot",
    "PonyGenerate": "Pony Generate",
    "PonyUpscaleImage": "Pony Upscale Image",
    "PonySaveImage": "Pony Save Image",
}
