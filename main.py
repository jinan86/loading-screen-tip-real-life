"""Funniest Loading Screen Tip for Real Life — one fake-helpful tip."""


def build_line() -> str:
    return (
        "Tip: Your new password cannot match your old password, "
        "which you will finally remember five minutes after you change it."
    )


def validate_line(line: str) -> str:
    text = line.strip()
    if not 1 <= len(text.encode("utf-8")) <= 160:
        raise ValueError("entry must be 1-160 UTF-8 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    import os

    line = validate_line(build_line())
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
