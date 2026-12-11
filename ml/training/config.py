
from pathlib import Path
import torch

# Project paths
ML_DIR = Path(__file__).resolve().parents[1]

DATASET_DIR = ML_DIR / "datasets"
RAW_DATA_DIR = DATASET_DIR / "raw"
PROCESSED_DATA_DIR = DATASET_DIR / "processed"
COMBINED_DATA_DIR = DATASET_DIR / "combined"

MODEL_DIR = ML_DIR / "models"
ADAPTER_DIR = MODEL_DIR / "adapters"
MERGED_DIR = MODEL_DIR / "merged"

# Base model
MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

# Training dataset
TRAIN_FILE = COMBINED_DATA_DIR / "train.jsonl"

# LoRA settings
LORA_R = 16
LORA_ALPHA = 32
LORA_DROPOUT = 0.05

# Training parameters
NUM_EPOCHS = 3
BATCH_SIZE = 2
GRADIENT_ACCUMULATION_STEPS = 4
LEARNING_RATE = 2e-4
MAX_SEQ_LENGTH = 1024

# GPU configuration
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
GPU_COUNT = torch.cuda.device_count()

print(f"Training device: {DEVICE}")
print(f"Available GPUs: {GPU_COUNT}")
