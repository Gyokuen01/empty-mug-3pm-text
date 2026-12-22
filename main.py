"""Write one short text from an empty desk mug at 3 PM.

The program is deterministic: every run writes exactly the same
UTF-8 text, with no clock, randomness, network, or input involved.
The text stays within the competition's 160-character cap.
"""

import os
from pathlib import Path


TEXT = (
    "it's 3pm, i'm empty, and i've been alone on this desk so long "
    "i named the crumbs. gerald says hi. we both vote: refill."
)
MAX_CHARACTERS = 160


def output_path():
    """Return the entry file inside the grader's output directory.

    A configured output directory wins, then the grader's mounted
    ``/output`` directory, then a local ``output`` folder for tests.
    The directory itself is never removed; only the file is written.
    """
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    grader_output = Path("/output")
    if grader_output.is_dir():
        return grader_output / "entry.txt"
    return Path("output") / "entry.txt"


def main():
    """Validate the text, then write it once as UTF-8."""
    if not 1 <= len(TEXT) <= MAX_CHARACTERS:
        raise ValueError("entry text must be 1 to 160 characters")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
