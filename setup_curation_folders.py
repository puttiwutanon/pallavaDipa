#!/usr/bin/env python3
"""
Creates empty curation folders matching your existing IAST(ไทย) naming style.
- Does NOT copy any images.
- Does NOT rename or delete any existing files/folders.

Usage:
    python setup_curation_folders.py
"""

from pathlib import Path
import unicodedata

DATASETS_DIR = Path("datasets")
AKSHARAS_DIR = DATASETS_DIR / "aksharas"

BARE_DIR = AKSHARAS_DIR / "Bare-consonants_(พยัญชนะตัวเต็ม)"
SUBSCRIPT_DIR = AKSHARAS_DIR / "Stacked_conjuncts(พยัญชนะตัวเชิง)"
INITIAL_VOWELS_DIR = AKSHARAS_DIR / "vowels(สระ)" / "initial_vowels(สระลอย)"
DEPENDENT_VOWELS_DIR = AKSHARAS_DIR / "vowels(สระ)" / "dependant_vowels(สระจม)"

# Missing Pali retroflex consonant to complete the 35-consonant set
EXTRA_BARE_CONSONANTS = [
    "ḷa(ฬ)",
]

# Extra subscript-only form (superscript 'r' used in Sanskrit clusters like dharmma)
EXTRA_SUBSCRIPTS = [
    "repha(เรผะ)",
]

# สระลอย (Independent / Initial Vowels)
INITIAL_VOWELS = [
    "a(อะ)",
    "ā(อา)",
    "i(อิ)",
    "ī(อี)",
    "u(อุ)",
    "ū(อู)",
    "ṛ(ฤ)",
    "ṝ(ฤๅ)",
    "ḷ(ฦ)",
    "ḹ(ฦๅ)",
    "e(เอ)",
    "ai(ไอ)",
    "o(โอ)",
    "au(เอา)",
]

# สระจมและเครื่องหมาย (Dependent Vowels & Modifiers)
DEPENDENT_VOWELS = [
    "ā(-า)",
    "i(-ิ)",
    "ī(-ี)",
    "u(-ุ)",
    "ū(-ู)",
    "ṛ(-ฤ)",
    "e(เ-)",
    "ai(ไ-)",
    "o(โ-)",
    "au(เ-า)",
    "ṃ(-ํ_นิคหิต)",
    "ḥ(-ะ_วิสรรชนีย์)",
    "virama(-์_วิราม)",
]


def make_dir(path: Path) -> bool:
    """Create directory (NFC-normalized) if it does not already exist."""
    norm_path = Path(unicodedata.normalize("NFC", str(path)))
    if norm_path.exists():
        return False
    norm_path.mkdir(parents=True, exist_ok=True)
    return True


def main() -> None:
    if not BARE_DIR.exists():
        raise FileNotFoundError(f"Could not find bare consonants folder: {BARE_DIR.resolve()}")

    created = 0

    # 1. Add missing bare consonant folder(s)
    for name in EXTRA_BARE_CONSONANTS:
        if make_dir(BARE_DIR / name):
            print(f"[CREATED] {BARE_DIR / name}")
            created += 1

    # 2. Copy all consonant folder names (empty) into Stacked_conjuncts(พยัญชนะตัวเชิง)
    SUBSCRIPT_DIR.mkdir(parents=True, exist_ok=True)
    bare_folders = sorted(p.name for p in BARE_DIR.iterdir() if p.is_dir())

    for name in bare_folders + EXTRA_SUBSCRIPTS:
        if make_dir(SUBSCRIPT_DIR / name):
            print(f"[CREATED] {SUBSCRIPT_DIR / name}")
            created += 1

    # 3. Create initial_vowels(สระลอย) folders
    INITIAL_VOWELS_DIR.mkdir(parents=True, exist_ok=True)
    for name in INITIAL_VOWELS:
        if make_dir(INITIAL_VOWELS_DIR / name):
            print(f"[CREATED] {INITIAL_VOWELS_DIR / name}")
            created += 1

    # 4. Create dependant_vowels(สระจม) folders
    DEPENDENT_VOWELS_DIR.mkdir(parents=True, exist_ok=True)
    for name in DEPENDENT_VOWELS:
        if make_dir(DEPENDENT_VOWELS_DIR / name):
            print(f"[CREATED] {DEPENDENT_VOWELS_DIR / name}")
            created += 1

    print(f"\nDone! Created {created} new empty folders. No images were copied or modified.")
    print(f"  Bare consonants     : {len(list(BARE_DIR.iterdir()))} folders")
    print(f"  Subscript consonants: {len(list(SUBSCRIPT_DIR.iterdir()))} folders")
    print(f"  Initial vowels      : {len(list(INITIAL_VOWELS_DIR.iterdir()))} folders")
    print(f"  Dependent vowels    : {len(list(DEPENDENT_VOWELS_DIR.iterdir()))} folders")


if __name__ == "__main__":
    main()