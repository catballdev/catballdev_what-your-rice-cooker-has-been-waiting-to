"""Competition entrypoint for emitting line.txt into the configured output directory.

Reads line.txt relative to this module so invocation from any working directory
produces a deterministic, world-readable entry.txt.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt byte-for-byte to entry.txt in MAKEFUN_OUTPUT_DIR."""
    # Resolve relative to this script so execution from another CWD still finds line.txt.
    line_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    # Copy raw bytes to preserve exact UTF-8 encoding and trailing newline across runs.
    entry_path.write_bytes(line_path.read_bytes())
    # Ensure world-readable permissions regardless of the caller's umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
