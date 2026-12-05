"""Print and persist the 2027 Bitcoin and AI prediction entry."""

from __future__ import annotations

from collections.abc import Iterable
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


def write_to_first_writable_path(paths: Iterable[Path], content: str) -> Path | None:
    """Write text content to the first writable path in order, returning it or None."""
    # Prefer the container output mount, then system temp, then a local workspace fallback.
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Persist the entry line with a trailing newline and print it to stdout."""
    write_to_first_writable_path(OUTPUT_PATHS, f"{ENTRY}\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
