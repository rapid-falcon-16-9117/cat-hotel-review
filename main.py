"""Cat Hotel Review: One Line, No Mercy.

Writes the final one-line cat hotel review to entry.txt in the
output directory ($MAKEFUN_OUTPUT_DIR or /output).
"""

import os

ENTRY = (
    "One star: the 'ocean-view suite' is a 40cm windowsill, "
    "the buffet opens whenever the human wakes up, "
    "and checkout is a vet appointment."
)


def main() -> None:
    # Gate self-check (competition.yaml: entry.txt must be 1-159 chars).
    if not 1 <= len(ENTRY) <= 159:
        raise SystemExit(
            f"ENTRY is {len(ENTRY)} characters, outside the 1-159 gate"
        )
    if not ENTRY.strip():
        raise SystemExit("ENTRY is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
