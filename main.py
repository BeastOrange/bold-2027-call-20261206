"""Print and persist the 2027 Bitcoin and AI prediction entry."""

from __future__ import annotations

from pathlib import Path

ENTRY = (
    "By Oct 31, 2027, OpenAI, Anthropic, or xAI ships native Bitcoin L402 "
    "pay-per-token API billing, pushing public Lightning Network capacity "
    "past 20,000 BTC."
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry(line: str) -> Path | None:
    """Write the entry line with a trailing newline to the first writable path."""
    payload = f"{line}\n"
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(payload, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Persist the entry line and print it to stdout."""
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
