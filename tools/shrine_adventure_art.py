"""Pixel art for the twilight animals, their shrine keeper, and the offering chest."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "src/generated/resources/assets/sakura_bloom/textures"


def save(image, name):
    path = OUT / (name + ".png")
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)


def shrine_items():
    from interstice_art import offering_wood
    from adventure_sprites import talisman
    save(talisman(), "item/sakura_talisman")
    for part in ("side", "rim", "slot"):
        save(offering_wood(part), "block/offering_" + part)


if __name__ == "__main__":
    from spirit_models import animal
    for name in ("dusk_fox", "ink_wolf", "gloom_hare"):
        animal(name)
    shrine_items()
