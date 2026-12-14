from trl import SFTConfig

training_args = SFTConfig(
    output_dir="./devops_qwen",

    # Dataset
    dataset_text_field="text",
    max_length=512,

    # Training
    learning_rate=2e-4,
    per_device_train_batch_size=1,
    gradient_accumulation_steps=8,
    num_train_epochs=1,

    # Optimization
    warmup_ratio=0.03,
    weight_decay=0.01,
    lr_scheduler_type="cosine",

    # Precision
    fp16=True,
    bf16=False,

    # Memory optimization
    gradient_checkpointing=True,

    # Logging and checkpoints
    logging_steps=5,
    save_strategy="epoch",
    save_total_limit=2,

    # Reporting
    report_to="none",

    # Reproducibility
    seed=42,
)