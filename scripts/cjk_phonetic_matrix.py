"""A toy CJK phonetic matrix + mnemonic scene builder.

Stdlib only. The point is illustrative: shared Sino-Xenic readings make a
single mental 'actor' reusable across Mandarin, Japanese, and Korean.
"""

# A tiny slice of the phonetic matrix. Readings are approximate/illustrative;
# kanji often carry additional native (kun) readings.
MATRIX = [
    # char, meaning, Mandarin, Japanese (on), Korean (Sino)
    ("学", "learn",  "xué",  "gaku", "hak"),
    ("明", "bright", "míng", "mei",  "myeong"),
    ("国", "country","guó",  "koku", "guk"),
    ("馬", "horse",  "mǎ",   "ma",   "ma"),
    ("門", "gate",   "mén",  "mon",  "mun"),
    ("水", "water",  "shuǐ", "sui",  "su"),
    ("火", "fire",   "huǒ",  "ka",   "hwa"),
    ("山", "mountain","shān","san",  "san"),
    ("人", "person", "rén",  "jin",  "in"),
    ("日", "sun",    "rì",   "nichi","il"),
    ("月", "moon",   "yuè",  "getsu","wol"),
    ("休", "rest",   "xiū",  "kyū",  "hyu"),
]

ACTORS = {"m": "Marilyn Monroe", "g": "Gandalf", "k": "Kafka", "h": "Houdini",
          "s": "Socrates", "x": "Xena", "n": "Neo", "r": "R2-D2"}
SETS = {"ing": "swing", "ei": "bay", "eong": "lung", "uo": "volcano",
        "oku": "bookshop", "uk": "ukulele", "an": "ranch"}
TONES = {"1": "a bright spotlight", "2": "bursting into flames",
         "3": "a quiet echo", "4": "a falling anvil", "5": "a neutral shrug"}


def scene(reading: str, tone: str = "2") -> str:
    lo = reading.lower()
    actor = next((a for k, a in ACTORS.items() if lo.startswith(k)), "a mystery figure")
    setting = next((s for k, s in SETS.items() if k in lo), "an empty room")
    effect = TONES.get(tone, TONES["2"])
    return f"{actor} in {setting}, {effect}"


if __name__ == "__main__":
    print(f"{'char':4} {'meaning':9} {'Mandarin':9} {'Japanese':9} {'Korean':8} | sample scene")
    for char, meaning, zh, ja, ko in MATRIX:
        print(f"{char:4} {meaning:9} {zh:9} {ja:9} {ko:8} | {scene(zh, '2')}")
