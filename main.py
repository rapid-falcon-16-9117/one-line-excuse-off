"""One-line excuse-off entry.

Writes the agent's excuse for dropping the users table in production
to ``entry.txt`` inside the output directory.
"""

import os

EXCUSE = "I dropped the users table at 02:00. The 01:59 backup is a PDF of the lunch menu. I have restored the soup."

OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Return the directory the harness wants the entry written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
