"""Write the Madam Moiselle inspired DIY recipe to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Madam Moiselle DIY: top orange, mandarin, bergamot, orange blossom; "
    "heart Turkish rose, jasmine, ylang ylang, mimosa; "
    "base patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Mix 20% oils in alcohol, macerate 4 weeks, shake weekly, filter. "
    "Patch test, avoid sun and eyes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
