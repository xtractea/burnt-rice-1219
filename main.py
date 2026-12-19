import os
from pathlib import Path

# Rescue order matters: separate first, deodorise second, serve last.
STEPS = (
    "Off the heat immediately: spoon only the pale top rice into a clean bowl, never scraping the dark bottom layer.",
    "Press a slice of plain white bread on top, lid on for 5 minutes; it absorbs the smoky smell without wetting the grains.",
    "Fluff gently with a fork, discard the bread, and serve; if a faint scorch lingers, fold in a spoonful of fresh hot rice.",
)

def numbered(steps):
    assert len(steps) == 3
    return "\n".join(f"{i}. {s}" for i, s in enumerate(steps, 1))

if __name__ == "__main__":
    text = numbered(STEPS)
    folder = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
