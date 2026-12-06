import os

ROAST = "Overhyped AI agents are autocomplete in a blazer, scheduling meetings to rename every hallucination a workflow."


def main():
    if not 1 <= len(ROAST) <= 160:
        raise ValueError("roast must be 1 to 160 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ROAST + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
