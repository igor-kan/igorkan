"""Compare Romance-language cognates with a normalized similarity ratio.

Stdlib only. Illustrates the "intercomprehension" idea: shared Latin roots
remain recognizable under the phonetic 'costume' of each language.
"""
from difflib import SequenceMatcher

COGNATES = [
    # Latin, Spanish, Italian, Portuguese, French, English
    ("MANUS",   "mano",     "mano",       "mão",     "main",   "hand"),
    ("TEMPUS",  "tiempo",   "tempo",      "tempo",   "temps",  "time"),
    ("AMICUS",  "amigo",    "amico",      "amigo",   "ami",    "friend"),
    ("NOCTEM",  "noche",    "notte",      "noite",   "nuit",   "night"),
    ("AQUA",    "agua",     "acqua",      "água",    "eau",    "water"),
    ("FOCUS",   "fuego",    "fuoco",      "fogo",    "feu",    "fire"),
    ("FERRUM",  "hierro",   "ferro",      "ferro",   "fer",    "iron"),
    ("FLOREM",  "flor",     "fiore",      "flor",    "fleur",  "flower"),
    ("LUPUS",   "lobo",     "lupo",       "lobo",    "loup",   "wolf"),
    ("LEGERE",  "leer",     "leggere",    "ler",     "lire",   "read"),
    ("VITAM",   "vida",     "vita",       "vida",    "vie",    "life"),
]


def ratio(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


if __name__ == "__main__":
    langs = ["Spanish", "Italian", "Portuguese", "French"]
    for row in COGNATES:
        latin, *forms = row
        scores = ", ".join(f"{l[:2]}={ratio(forms[0], f):.2f}"
                           for l, f in zip(langs, forms[:4]))
        print(f"{latin:8s} {forms[0]:9s} | {scores}")
