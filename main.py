import os

# One original game, exactly four lines: name, hook, first-30-seconds loop, replay engine.
PITCH = (
    "Tidekeeper's Ledger\n"
    "You open and close sluice gates to shepherd glowing glass eels home before the tide turns, and every mistimed gate sends them spiraling into the wrong channel.\n"
    "In the first 30 seconds you tap a sluice to split the first eel school, watch the current bend, and race to close the gate before the surge sweeps them past the nursery pools.\n"
    "Every run deals a fresh delta of nine channels, a new five-surge tide chart, and a different migrating species — eels, crabs, lanternfish — each with its own speed and panic, so no two runs share a map, a tide, or a rescue."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
