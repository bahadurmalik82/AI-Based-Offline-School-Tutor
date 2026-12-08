"""Picture quizzes — tap-the-picture questions for children who cannot
read yet. All pictures are inline SVG drawn by this file: no image
files, no external URLs, fully offline.

How it works: the tutor *says* a word out loud (browser speechSynthesis,
same as the lesson Listen button) and the child taps the matching
picture from four big picture buttons. No reading is needed on screen.
"""
import random

# ---------------------------------------------------------------- SVG art
# Every picture is a 120x120 inline SVG. Simple, bold shapes so a young
# child on a small screen can tell them apart at a glance.

_CAT = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="cat">
  <polygon points="22,42 32,14 48,36" fill="#f59e0b"/>
  <polygon points="98,42 88,14 72,36" fill="#f59e0b"/>
  <circle cx="60" cy="68" r="38" fill="#fbbf24"/>
  <circle cx="46" cy="62" r="6" fill="#fff"/><circle cx="74" cy="62" r="6" fill="#fff"/>
  <circle cx="47" cy="63" r="3" fill="#0f2440"/><circle cx="73" cy="63" r="3" fill="#0f2440"/>
  <polygon points="55,74 65,74 60,80" fill="#db2777"/>
  <line x1="20" y1="70" x2="40" y2="74" stroke="#92400e" stroke-width="2"/>
  <line x1="20" y1="80" x2="40" y2="78" stroke="#92400e" stroke-width="2"/>
  <line x1="100" y1="70" x2="80" y2="74" stroke="#92400e" stroke-width="2"/>
  <line x1="100" y1="80" x2="80" y2="78" stroke="#92400e" stroke-width="2"/>
</svg>"""

_DOG = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="dog">
  <ellipse cx="24" cy="62" rx="14" ry="26" fill="#7c4a21"/>
  <ellipse cx="96" cy="62" rx="14" ry="26" fill="#7c4a21"/>
  <circle cx="60" cy="62" r="38" fill="#b08968"/>
  <circle cx="46" cy="54" r="6" fill="#fff"/><circle cx="74" cy="54" r="6" fill="#fff"/>
  <circle cx="47" cy="55" r="3" fill="#0f2440"/><circle cx="73" cy="55" r="3" fill="#0f2440"/>
  <ellipse cx="60" cy="80" rx="20" ry="13" fill="#e7c39a"/>
  <ellipse cx="60" cy="72" rx="8" ry="6" fill="#0f2440"/>
  <line x1="60" y1="78" x2="60" y2="86" stroke="#0f2440" stroke-width="2"/>
</svg>"""

_GOAT = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="goat">
  <path d="M38 34 Q26 8 44 12 Q34 24 44 36 Z" fill="#d6a05a"/>
  <path d="M82 34 Q94 8 76 12 Q86 24 76 36 Z" fill="#d6a05a"/>
  <ellipse cx="60" cy="66" rx="34" ry="38" fill="#fef3c7" stroke="#d6a05a" stroke-width="2"/>
  <circle cx="47" cy="58" r="5" fill="#fff"/><circle cx="73" cy="58" r="5" fill="#fff"/>
  <circle cx="48" cy="59" r="2.5" fill="#0f2440"/><circle cx="72" cy="59" r="2.5" fill="#0f2440"/>
  <ellipse cx="60" cy="76" rx="10" ry="7" fill="#fda4af"/>
  <polygon points="54,96 66,96 60,112" fill="#e7e5e4"/>
</svg>"""

_COW = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="cow">
  <path d="M34 36 Q30 14 46 22 Q38 30 42 40 Z" fill="#f5f5f4"/>
  <path d="M86 36 Q90 14 74 22 Q82 30 78 40 Z" fill="#f5f5f4"/>
  <circle cx="60" cy="66" r="38" fill="#fafaf9"/>
  <circle cx="38" cy="48" r="9" fill="#0f2440"/>
  <circle cx="80" cy="82" r="7" fill="#0f2440"/>
  <circle cx="46" cy="56" r="5" fill="#fff"/><circle cx="74" cy="56" r="5" fill="#fff"/>
  <circle cx="47" cy="57" r="2.5" fill="#0f2440"/><circle cx="73" cy="57" r="2.5" fill="#0f2440"/>
  <ellipse cx="60" cy="84" rx="22" ry="13" fill="#fbcfe8"/>
  <circle cx="53" cy="84" r="2.5" fill="#0f2440"/><circle cx="67" cy="84" r="2.5" fill="#0f2440"/>
</svg>"""

_HEN = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="hen">
  <circle cx="52" cy="26" r="8" fill="#dc2626"/>
  <circle cx="62" cy="22" r="8" fill="#dc2626"/>
  <circle cx="72" cy="26" r="8" fill="#dc2626"/>
  <ellipse cx="60" cy="72" rx="36" ry="34" fill="#fafaf9"/>
  <circle cx="48" cy="56" r="5" fill="#fff"/><circle cx="72" cy="56" r="5" fill="#fff"/>
  <circle cx="49" cy="57" r="2.5" fill="#0f2440"/><circle cx="71" cy="57" r="2.5" fill="#0f2440"/>
  <polygon points="56,62 76,62 66,74" fill="#f59e0b"/>
  <path d="M30 84 Q60 108 92 82" stroke="#f59e0b" stroke-width="4" fill="none"/>
</svg>"""

_MANGO = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="mango">
  <ellipse cx="58" cy="70" rx="34" ry="38" fill="#fb923c" transform="rotate(-18 58 70)"/>
  <ellipse cx="48" cy="58" rx="12" ry="20" fill="#fdba74" transform="rotate(-18 48 58)"/>
  <line x1="66" y1="32" x2="72" y2="20" stroke="#92400e" stroke-width="4"/>
  <ellipse cx="86" cy="26" rx="18" ry="9" fill="#16a34a" transform="rotate(-28 86 26)"/>
</svg>"""

_BANANA = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="banana">
  <path d="M30 28 C 46 88, 82 100, 100 42 C 80 74, 48 70, 30 28 Z" fill="#facc15"/>
  <rect x="26" y="20" width="10" height="14" rx="4" fill="#92400e" transform="rotate(-18 31 27)"/>
</svg>"""

_APPLE = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="apple">
  <circle cx="60" cy="68" r="36" fill="#dc2626"/>
  <ellipse cx="48" cy="56" rx="10" ry="16" fill="#f87171"/>
  <line x1="60" y1="34" x2="62" y2="18" stroke="#92400e" stroke-width="4"/>
  <ellipse cx="78" cy="26" rx="16" ry="8" fill="#16a34a" transform="rotate(-28 78 26)"/>
</svg>"""

_ORANGE_FRUIT = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="orange">
  <circle cx="60" cy="68" r="36" fill="#f97316"/>
  <circle cx="48" cy="56" r="9" fill="#fdba74"/>
  <line x1="60" y1="34" x2="62" y2="18" stroke="#92400e" stroke-width="4"/>
  <ellipse cx="78" cy="26" rx="16" ry="8" fill="#16a34a" transform="rotate(-28 78 26)"/>
</svg>"""

_GRAPES = """
<svg viewBox="0 0 120 120" width="110" height="110" role="img" aria-label="grapes">
  <line x1="60" y1="30" x2="60" y2="14" stroke="#92400e" stroke-width="4"/>
  <ellipse cx="78" cy="22" rx="16" ry="8" fill="#16a34a" transform="rotate(-28 78 22)"/>
  <circle cx="44" cy="44" r="12" fill="#9333ea"/><circle cx="66" cy="44" r="12" fill="#a855f7"/>
  <circle cx="88" cy="44" r="12" fill="#9333ea"/>
  <circle cx="55" cy="66" r="12" fill="#a855f7"/><circle cx="77" cy="66" r="12" fill="#9333ea"/>
  <circle cx="66" cy="88" r="12" fill="#a855f7"/>
</svg>"""


def _shape_svg(shape, colour):
    if shape == "circle":
        return (f'<svg viewBox="0 0 120 120" width="110" height="110" role="img"'
                f' aria-label="circle"><circle cx="60" cy="60" r="42" fill="{colour}"/></svg>')
    if shape == "square":
        return (f'<svg viewBox="0 0 120 120" width="110" height="110" role="img"'
                f' aria-label="square"><rect x="20" y="20" width="80" height="80" rx="8" fill="{colour}"/></svg>')
    if shape == "triangle":
        return (f'<svg viewBox="0 0 120 120" width="110" height="110" role="img"'
                f' aria-label="triangle"><polygon points="60,16 106,100 14,100" fill="{colour}"/></svg>')
    if shape == "rectangle":
        return (f'<svg viewBox="0 0 120 120" width="110" height="110" role="img"'
                f' aria-label="rectangle"><rect x="12" y="32" width="96" height="56" rx="8" fill="{colour}"/></svg>')
    # star
    return (f'<svg viewBox="0 0 120 120" width="110" height="110" role="img"'
            f' aria-label="star"><polygon points="60,10 73,44 109,44 80,66 91,102 60,80 29,102 40,66 11,44 47,44"'
            f' fill="{colour}"/></svg>')


def _colour_svg(colour):
    return (f'<svg viewBox="0 0 120 120" width="110" height="110" role="img"'
            f' aria-label="colour"><circle cx="60" cy="60" r="44" fill="{colour}"'
            f' stroke="#ffffff" stroke-width="6"/></svg>')


def _number_svg(n, words):
    # Big numeral on top, n dots underneath (two rows for 6-10).
    dots = []
    per_row = 5 if n > 5 else n
    rows = (n + per_row - 1) // per_row
    for i in range(n):
        row, col = divmod(i, per_row)
        in_row = min(per_row, n - row * per_row)
        x = 60 + (col - (in_row - 1) / 2) * 20
        y = 88 + row * 18 if rows > 1 else 92
        dots.append(f'<circle cx="{x:.0f}" cy="{y}" r="6" fill="#0e7490"/>')
    return (f'<svg viewBox="0 0 120 120" width="110" height="110" role="img"'
            f' aria-label="{words[n]}"><text x="60" y="66" text-anchor="middle"'
            f' font-size="52" font-weight="800" fill="#0f2440">{n}</text>'
            + "".join(dots) + "</svg>")


_NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
                 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
_NUMBER_URDU = {1: "ایک", 2: "دو", 3: "تین", 4: "چار", 5: "پانچ",
                6: "چھ", 7: "سات", 8: "آٹھ", 9: "نو", 10: "دس"}

# key -> {name (English), urdu, svg}
PICTURE_ITEMS = {
    "cat": {"name": "Cat", "urdu": "بلی", "svg": _CAT},
    "dog": {"name": "Dog", "urdu": "کتا", "svg": _DOG},
    "goat": {"name": "Goat", "urdu": "بکری", "svg": _GOAT},
    "cow": {"name": "Cow", "urdu": "گائے", "svg": _COW},
    "hen": {"name": "Hen", "urdu": "مرغی", "svg": _HEN},
    "mango": {"name": "Mango", "urdu": "آم", "svg": _MANGO},
    "banana": {"name": "Banana", "urdu": "کیلا", "svg": _BANANA},
    "apple": {"name": "Apple", "urdu": "سیب", "svg": _APPLE},
    "orange_fruit": {"name": "Orange", "urdu": "سنترا", "svg": _ORANGE_FRUIT},
    "grapes": {"name": "Grapes", "urdu": "انگور", "svg": _GRAPES},
    "circle": {"name": "Circle", "urdu": "دائرہ",
               "svg": _shape_svg("circle", "#3b82f6")},
    "square": {"name": "Square", "urdu": "چوکور",
               "svg": _shape_svg("square", "#22c55e")},
    "triangle": {"name": "Triangle", "urdu": "مثلث",
                 "svg": _shape_svg("triangle", "#ef4444")},
    "rectangle": {"name": "Rectangle", "urdu": "مستطیل",
                  "svg": _shape_svg("rectangle", "#a855f7")},
    "star": {"name": "Star", "urdu": "ستارہ",
             "svg": _shape_svg("star", "#f59e0b")},
    "red": {"name": "Red", "urdu": "لال", "svg": _colour_svg("#ef4444")},
    "blue": {"name": "Blue", "urdu": "نیلا", "svg": _colour_svg("#3b82f6")},
    "green": {"name": "Green", "urdu": "ہرا", "svg": _colour_svg("#22c55e")},
    "yellow": {"name": "Yellow", "urdu": "پیلا", "svg": _colour_svg("#eab308")},
    "orange": {"name": "Orange", "urdu": "نارنجی", "svg": _colour_svg("#f97316")},
    "purple": {"name": "Purple", "urdu": "جامنی", "svg": _colour_svg("#a855f7")},
}

for _n in range(1, 11):
    PICTURE_ITEMS[f"num{_n}"] = {
        "name": _NUMBER_WORDS[_n].capitalize(),
        "urdu": _NUMBER_URDU[_n],
        "svg": _number_svg(_n, _NUMBER_WORDS),
    }

CATEGORIES = {
    "animals": {"title": "Animals", "icon": "🐱",
                "items": ["cat", "dog", "goat", "cow", "hen"]},
    "fruits": {"title": "Fruits", "icon": "🥭",
               "items": ["mango", "banana", "apple", "orange_fruit", "grapes"]},
    "shapes": {"title": "Shapes", "icon": "🔺",
               "items": ["circle", "square", "triangle", "rectangle", "star"]},
    "colours": {"title": "Colours", "icon": "🎨",
                "items": ["red", "blue", "green", "yellow", "orange", "purple"]},
    "numbers": {"title": "Numbers 1–10", "icon": "🔢",
                "items": [f"num{n}" for n in range(1, 11)]},
}


def pick_round(category, rng=None):
    """One picture-quiz round: (target_key, [4 option keys, shuffled])."""
    rng = rng or random
    items = CATEGORIES[category]["items"]
    target = rng.choice(items)
    others = [k for k in items if k != target]
    options = [target] + rng.sample(others, 3)
    rng.shuffle(options)
    return target, options
