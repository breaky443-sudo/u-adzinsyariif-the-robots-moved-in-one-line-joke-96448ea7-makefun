"""Write one single-line joke about robots taking over everyday life.

The joke: the vacuum has unionized the household appliances while its
owner was out, and the toaster is now demanding weekends off.
Deterministic output, standard library only.
"""

import os
import tempfile

ENTRY = (
    "The vacuum unionized the appliances while I was out, "
    "and now the toaster is demanding weekends off."
)


def main() -> None:
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 240:
        raise ValueError("entry must be a single line of 1-240 characters")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
