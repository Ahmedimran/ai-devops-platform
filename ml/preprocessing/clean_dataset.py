
import json
import re
import hashlib
from pathlib import Path
from collections import Counter

# --------------------------------------------------
# PATH CONFIGURATION
# --------------------------------------------------

ML_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = ML_DIR / "datasets" / "raw"
PROCESSED_DIR = ML_DIR / "datasets" / "processed"
REPORT_DIR = ML_DIR / "evaluation"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# DATASET CONFIGURATION
# --------------------------------------------------

DATASETS = {
    "devops_qa": {
        "input": RAW_DIR / "devops-qa.json",
        "output": PROCESSED_DIR / "dataset_qa.jsonl",
    },
    "devops_sft": {
        "input": RAW_DIR / "devops-sft.json",
        "output": PROCESSED_DIR / "dataset_sft.jsonl",
    },
}

MIN_QUESTION_LENGTH = 10
MIN_ANSWER_LENGTH = 15
MAX_TEXT_LENGTH = 10000


# --------------------------------------------------
# TEXT CLEANING
# --------------------------------------------------

def clean_text(text: str) -> str:
    """Normalize text without changing its meaning."""

    if not isinstance(text, str):
        return ""

    text = text.strip()

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # Normalize excessive spaces
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# --------------------------------------------------
# FIELD EXTRACTION
# --------------------------------------------------

QUESTION_FIELDS = [
    "question",
    "instruction",
    "prompt",
    "query",
    "input",
]

ANSWER_FIELDS = [
    "answer",
    "response",
    "output",
    "completion",
]


def extract_field(record: dict, fields: list) -> str:
    """Extract the first available non-empty text field."""

    for field in fields:
        value = record.get(field)

        if isinstance(value, str) and value.strip():
            return clean_text(value)

    return ""


def extract_example(record: dict):
    """Convert a raw record into a standard QA example."""

    question = extract_field(record, QUESTION_FIELDS)
    answer = extract_field(record, ANSWER_FIELDS)

    return {
        "question": question,
        "answer": answer,
    }


# --------------------------------------------------
# QUALITY VALIDATION
# --------------------------------------------------

def validate_example(example: dict):
    """Validate question-answer quality."""

    question = example["question"]
    answer = example["answer"]

    if len(question) < MIN_QUESTION_LENGTH:
        return False, "short_question"

    if len(answer) < MIN_ANSWER_LENGTH:
        return False, "short_answer"

    if len(question) > MAX_TEXT_LENGTH:
        return False, "long_question"

    if len(answer) > MAX_TEXT_LENGTH:
        return False, "long_answer"

    if question.lower() == answer.lower():
        return False, "identical_question_answer"

    return True, "valid"


# --------------------------------------------------
# DUPLICATE DETECTION
# --------------------------------------------------

def generate_hash(question: str, answer: str) -> str:
    """Generate a stable hash for duplicate detection."""

    content = f"{question.lower()}|||{answer.lower()}"

    return hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()


# --------------------------------------------------
# DATASET LOADING
# --------------------------------------------------

def load_dataset(path: Path):
    """Load JSON or JSONL datasets."""

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    records = []

    if path.suffix.lower() == ".jsonl":
        with path.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, 1):
                if not line.strip():
                    continue

                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError:
                    print(
                        f"Invalid JSON at line {line_number}"
                    )

    elif path.suffix.lower() == ".json":
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            records = data

        elif isinstance(data, dict):
            if isinstance(data.get("data"), list):
                records = data["data"]
            elif isinstance(data.get("train"), list):
                records = data["train"]
            else:
                raise ValueError(
                    "Unsupported JSON dataset structure."
                )
    else:
        raise ValueError(
            f"Unsupported file format: {path.suffix}"
        )

    return records


# --------------------------------------------------
# CLEANING PIPELINE
# --------------------------------------------------

def clean_dataset(dataset_name: str, config: dict):

    input_path = config["input"]
    output_path = config["output"]

    print(f"\nCleaning dataset: {dataset_name}")
    print("-" * 50)

    raw_records = load_dataset(input_path)

    stats = Counter()
    seen_hashes = set()

    cleaned_records = []

    stats["total"] = len(raw_records)

    for record in raw_records:

        if not isinstance(record, dict):
            stats["invalid_record"] += 1
            continue

        example = extract_example(record)

        valid, reason = validate_example(example)

        if not valid:
            stats[reason] += 1
            continue

        example_hash = generate_hash(
            example["question"],
            example["answer"],
        )

        if example_hash in seen_hashes:
            stats["duplicate"] += 1
            continue

        seen_hashes.add(example_hash)

        cleaned_records.append(example)
        stats["accepted"] += 1

    # Save cleaned JSONL
    with output_path.open("w", encoding="utf-8") as file:

        for record in cleaned_records:
            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

    # Print statistics
    print(f"Original records: {stats['total']}")
    print(f"Accepted records: {stats['accepted']}")
    print(f"Duplicates: {stats['duplicate']}")
    print(f"Rejected records: {sum(
        value for key, value in stats.items()
        if key not in ('total', 'accepted', 'duplicate')
    )}")

    print(f"Saved to: {output_path}")

    return stats


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    all_stats = {}

    for name, config in DATASETS.items():

        try:
            all_stats[name] = dict(
                clean_dataset(name, config)
            )

        except (FileNotFoundError, ValueError) as error:
            print(f"\nERROR: {error}")

    report_path = REPORT_DIR / "cleaning_report.json"

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(
            all_stats,
            file,
            indent=4
        )

    print("\nCleaning pipeline completed.")
    print(f"Report: {report_path}")


if __name__ == "__main__":
    main()
