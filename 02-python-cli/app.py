import argparse
from pathlib import Path


def clean_text(text: str) -> str:
    lines = []

    for line in text.splitlines():
        cleaned_line = " ".join(line.split())

        if cleaned_line:
            lines.append(cleaned_line)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="A simple text-cleaning CLI."
    )

    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)

    args = parser.parse_args()

    text = args.input.read_text(encoding='utf-8')
    cleaned = clean_text(text)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(cleaned +"\n", encoding='utf-8')

    print(f"Cleaned text saved to: {args.output}")


if __name__ == "__main__":
    main()

# test
# uv run python app.py data/messy.txt output/cleaned.txt