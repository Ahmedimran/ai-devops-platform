
try:
    from .config import LORA_R, LORA_ALPHA, LORA_DROPOUT
except ImportError:
    from config import LORA_R, LORA_ALPHA, LORA_DROPOUT

from peft import LoraConfig, TaskType


def get_lora_config():
    return LoraConfig(
        r=LORA_R,
        lora_alpha=LORA_ALPHA,
        lora_dropout=LORA_DROPOUT,
        bias="none",
        task_type=TaskType.CAUSAL_LM,
        target_modules=[
            "q_proj",
            "k_proj",
            "v_proj",
            "o_proj",
            "gate_proj",
            "up_proj",
            "down_proj",
        ],
    )
