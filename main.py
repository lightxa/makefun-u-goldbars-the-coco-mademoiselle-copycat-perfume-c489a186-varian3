"""Pocket solid perfume: original inspired-by balm from public notes.

Alcohol-free tin format, deliberately unlike a spray: the scent sits
close to skin, so the citrus opening is softer and the rose heart and
musky base do most of the work. Stdlib only, fully deterministic.
"""

TITLE = "Pocket Solid: Citrus-Rose Balm (inspired-by, not the original)"

# Exact batch for one 15 g tin. Drops are counted into the jojoba first
# so the blend macerates before it ever meets hot wax.
INGREDIENTS = (
    "Makes one 15g tin: 10g jojoba oil, 3.5g beeswax. "
    "Drops into the jojoba: Sicilian orange 8, bergamot FCF 6, "
    "May rose 5, jasmine 4, lychee fragrance oil 2, patchouli 2, "
    "vetiver 1, vanilla oleoresin 2, white musk fragrance oil 3."
)

METHOD = (
    "Cap and macerate 7 days dark, swirling daily. Melt beeswax in a "
    "heatproof cup over simmering water, take off heat, cool 1 minute, "
    "stir in scented oil, pour into tin. Set 2 hours, cure 48 hours."
)

FINISH = (
    "Warm a fingertip on the balm, press to wrists and neck. Honest "
    "note: recognisably citrus-rose over patchouli, vanilla and musk, "
    "but closer and softer than the spray, never identical. Patch "
    "test 24h first; FCF bergamot only, avoid broken skin, stop if "
    "irritated, keep tin cool."
)

ENTRY = "\n".join((TITLE, INGREDIENTS, METHOD, FINISH))


REQUIRED_NOTES = (
    "orange", "bergamot", "rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
)


def validate(text: str) -> None:
    """Enforce the 1-800 character gate and full public-note coverage."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-800")
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing public notes: {', '.join(missing)}")
    for safeguard in ("patch test", "fcf", "macerate 7 days"):
        if safeguard not in lowered:
            raise ValueError(f"missing safeguard: {safeguard}")


def main() -> int:
    import os

    text = ENTRY.strip()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
