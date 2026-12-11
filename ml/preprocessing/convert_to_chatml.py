def chatml_format(system, user, assistant):
    return (
        f"<|im_start|>system\n"
        f"{system}<|im_end|>\n"
        f"<|im_start|>user\n"
        f"{user}<|im_end|>\n"
        f"<|im_start|>assistant\n"
        f"{assistant}<|im_end|>"
    )


import json
from pathlib import Path

ML_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = ML_DIR / "datasets" / "raw"
PROCESSED_DIR = ML_DIR / "datasets" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def convert_record(record):

    instruction = record.get("instruction", "")
    input_text = record.get("input", "")
    output = record.get("output", "")

    user_message = instruction

    if input_text:
        user_message += "\n" + input_text

    return {
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": user_message
            },
            {
                "role": "assistant",
                "content": output
            }
        ]
    }


def convert_dataset(input_file, output_file):

    input_path = RAW_DIR / input_file
    output_path = PROCESSED_DIR / output_file

    with open(input_path, "r", encoding="utf-8") as file:
        records = json.load(file)

    converted = [
        convert_record(record)
        for record in records
    ]

    with open(output_path, "w", encoding="utf-8") as file:
        for record in converted:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"Converted {len(converted)} records.")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":

    convert_dataset(
        "dataset.json",
        "chatml_dataset.jsonl"
    )
