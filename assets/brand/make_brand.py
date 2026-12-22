# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
# ruff: noqa: E501  (the translated strings of the pictures are long lines on purpose)
"""Draw the README pictures as code, in the five languages of the READMEs, light and dark.

Every number in a picture is read from the constants of ``eilikrineia.py`` and written to
``assets/brand/numbers.json``; ``tests/test_brand_numbers.py`` fails when the code and that sheet
disagree, so a picture cannot keep a number the code no longer has.

Claim map (no picture without a claim)
--------------------------------------
- ``banner-<lang>-{light,dark}.svg``: the title and the thesis; the headline number is
  ``MAX_EXCERPT``, the most characters an auditor model ever sees of one piece of evidence.
- ``cards-<lang>-{light,dark}.svg``: four mechanisms with the number behind each: the length of a
  SHA-256 hash in hexadecimal (``len(GENESIS_PREV)``), the roles (``len(ROLES)``), the excerpt
  limit (``MAX_EXCERPT``) and the share of automated measurements sent to the semantic audit
  (``SAMPLE_RATE``).

The English README uses the files without a language code; the other four (``pt-BR``, ``es``,
``it``, ``he``) have their own. Hebrew pictures are drawn mirrored, right to left. Text is converted
to outlines and the SVG hash salt is fixed, so the pictures look the same without any installed
font and do not change between runs. Bidirectional text needs matplotlib 3.11 or newer.

Inputs
------
- ``eilikrineia.py`` (imported for its constants; nothing is run).

Outputs
-------
- Deterministic SVG files and ``numbers.json`` in ``assets/brand/``; one summary line is printed.

Usage
-----
    PYTHONDONTWRITEBYTECODE=1 python assets/brand/make_brand.py

Status
------
Presentation tooling for the README; it is not part of the ledger and no entry depends on it.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/eilikrineia
"""

import importlib.util
import json
import logging
import sys
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

REPO = "eilikrineia"
ACCENT = ("#9A5B00", "#F5A524")
SECOND = ("#0F766E", "#2DD4BF")


def constants():
    """Read the numbers of the pictures from the constants of ``eilikrineia.py``.

    Returns
    -------
    dict
        ``hash_hex``, ``roles``, ``excerpt_chars`` and ``sample_pct``.
    """
    root = Path(__file__).resolve().parents[2]
    spec = importlib.util.spec_from_file_location("eilikrineia", root / "eilikrineia.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["eilikrineia"] = module
    spec.loader.exec_module(module)
    return {
        "hash_hex": len(module.GENESIS_PREV),
        "roles": len(module.ROLES),
        "excerpt_chars": module.MAX_EXCERPT,
        "sample_pct": round(module.SAMPLE_RATE * 100),
    }


def sheet():
    """Write ``numbers.json``, the sheet of numbers that the test compares with the code."""
    (Path(__file__).resolve().parent / "numbers.json").write_text(
        json.dumps(constants(), indent=2) + "\n", encoding="utf-8"
    )


def numbers(lang):
    """Format the numbers of the pictures for one language.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.

    Returns
    -------
    dict
        ``hero`` and ``sub`` for the banner and ``cards`` for the card row.
    """
    n = constants()
    excerpt = localize(f"{n['excerpt_chars']:,}", lang)
    return {
        "hero": {"value": excerpt},
        "sub": {},
        "cards": [
            {"value": str(n["hash_hex"])},
            {"value": str(n["roles"])},
            {"value": excerpt},
            {"value": f"{n['sample_pct']}%", "bar": n["sample_pct"] / 100},
        ],
    }


def mark(c, t, x, y):
    """Draw the mark: five linked blocks, a hash chain.

    Parameters
    ----------
    c : Canvas
        Drawing surface.
    t : dict
        Theme colours.
    x, y : float
        Left end and height of the mark.
    """
    for i in range(5):
        bx = x + i * 17
        if i:
            c.rect(bx - 6, y - 0.7, 6, 1.4, fc=t["muted"], ec="none")
        c.box(bx, y - 5, 11, 10, 2, fc=t["accent"] if i == 4 else "none", ec=t["accent"], lw=1.2)


LANGS = {
    "en": {
        "dec": ".",
        "rtl": False,
        "kicker": "εἰλικρίνεια · A PUBLIC COMMITMENT LEDGER",
        "title": ("An agent says “done”.", "The ledger asks for the evidence first."),
        "thesis": "Nothing is edited; changing position is a visible correction.",
        "sub": "Signed hash chain · auditor from another vendor · Bitcoin timestamps · hashes only",
        "hero": "characters: the most an auditor\nmodel ever reads of one\npiece of evidence",
        "cards": (
            ("HEX CHARACTERS PER ENTRY HASH", "SHA-256. Each entry carries the\nhash of the one before it."),
            ("ROLES, EACH WITH ITS OWN KEY", "Agent, auditor, owner. The owner\nsigns the root and every key change."),
            ("CHARACTERS PER EXCERPT", "The most an auditor model sees of a\npiece of evidence. Big files go by hash."),
            ("AUTOMATED MEASUREMENTS SAMPLED", "Assertions to the owner are always\naudited by a model."),
        ),
    },
    "pt-BR": {
        "dec": ",",
        "rtl": False,
        "kicker": "εἰλικρίνεια · LIVRO-RAZÃO PÚBLICO DE COMPROMISSOS",
        "title": ("Um agente diz “feito”.", "O livro pede primeiro a evidência."),
        "thesis": "Nada é editado; mudar de posição é uma correção visível.",
        "sub": "Cadeia de hashes assinada · auditor de outro fornecedor · carimbos de tempo do Bitcoin · só hashes",
        "hero": "caracteres: o máximo que\num modelo auditor lê\nde uma evidência",
        "cards": (
            ("CARACTERES HEXADECIMAIS POR HASH", "SHA-256. Cada entrada leva o hash\nda anterior."),
            ("PAPÉIS, CADA UM COM A SUA CHAVE", "Agente, auditor e dono. O dono assina\na raiz e cada troca de chave."),
            (
                "CARACTERES POR TRECHO",
                "O máximo que o modelo auditor vê\nde uma evidência. Arquivos\ngrandes vão por hash.",
            ),
            ("MEDIÇÕES AUTOMÁTICAS AMOSTRADAS", "As afirmações ao dono são sempre\nauditadas por um modelo."),
        ),
    },
    "es": {
        "dec": ",",
        "rtl": False,
        "kicker": "εἰλικρίνεια · REGISTRO PÚBLICO DE COMPROMISOS",
        "title": ("Un agente dice «hecho».", "El registro pide primero la evidencia."),
        "thesis": "Nada se edita; cambiar de posición es una corrección visible.",
        "sub": "Cadena de hashes firmada · auditor de otro proveedor · sellos de tiempo de Bitcoin · solo hashes",
        "hero": "caracteres: lo máximo que\nun modelo auditor lee\nde una evidencia",
        "cards": (
            ("CARACTERES HEXADECIMALES POR HASH", "SHA-256. Cada entrada lleva el hash\nde la anterior."),
            (
                "ROLES, CADA UNO CON SU CLAVE",
                "Agente, auditor y dueño. El dueño\nfirma la raíz y cada cambio de clave.",
            ),
            (
                "CARACTERES POR EXTRACTO",
                "Lo máximo que el modelo auditor ve\nde una evidencia. Los archivos\ngrandes van por hash.",
            ),
            ("MEDICIONES AUTOMÁTICAS MUESTREADAS", "Las afirmaciones al dueño siempre las\naudita un modelo."),
        ),
    },
    "it": {
        "dec": ",",
        "rtl": False,
        "kicker": "εἰλικρίνεια · REGISTRO PUBBLICO DI IMPEGNI",
        "title": ("Un agente dice «fatto».", "Il registro chiede prima l'evidenza."),
        "thesis": "Nulla viene modificato; cambiare posizione è una correzione visibile.",
        "sub": "Catena di hash firmata · auditor di un altro fornitore · marche temporali di Bitcoin · solo hash",
        "hero": "caratteri: il massimo che un modello\nauditor legge di\nun’evidenza",
        "cards": (
            ("CARATTERI ESADECIMALI PER HASH", "SHA-256. Ogni voce porta l'hash\ndi quella precedente."),
            (
                "RUOLI, CIASCUNO CON LA SUA CHIAVE",
                "Agente, auditor e proprietario.\nIl proprietario firma la radice\ne ogni cambio di chiave.",
            ),
            (
                "CARATTERI PER ESTRATTO",
                "Il massimo che il modello auditor vede di\nun'evidenza. Per i file grandi si usa l'hash.",
            ),
            ("MISURE AUTOMATICHE CAMPIONATE", "Le affermazioni al proprietario sono\nsempre verificate da un modello."),
        ),
    },
    "he": {
        "dec": ".",
        "rtl": True,
        "kicker": "εἰλικρίνεια · פנקס התחייבויות ציבורי",
        "title": ("סוכן אומר «בוצע».", "הפנקס דורש קודם את הראיות."),
        "thesis": "שום דבר אינו נערך; שינוי עמדה הוא תיקון גלוי.",
        "sub": "שרשרת גיבוב חתומה · מבקר של ספק אחר · חותמות זמן של ביטקוין · גיבובים בלבד",
        "hero": "תווים: המקסימום שמודל מבקר\nקורא מפריט ראיה\nאחד",
        "cards": (
            ("תווים הקסדצימליים בגיבוב הרשומה", "הגיבוב הוא SHA-256. כל רשומה\nנושאת את הגיבוב של הקודמת."),
            ("תפקידים, לכל אחד מפתח משלו", "סוכן, מבקר ובעלים. הבעלים חותם\nעל השורש ועל כל החלפת מפתח."),
            ("תווים בקטע", "המקסימום שמודל מבקר רואה מפריט ראיה.\nקבצים גדולים מיוצגים בגיבוב שלהם."),
            ("מהמדידות האוטומטיות נדגמות", "הצהרות לבעלים נבדקות תמיד\nעל ידי מודל."),
        ),
    },
}


# ---------------------------------------------------------------------------------------------
# Drawing engine (shared by the repositories; the content above it is the only difference)
# ---------------------------------------------------------------------------------------------
OUT = Path(__file__).resolve().parent


def themes():
    """Return the light and dark colour sets, built from the accent colours of this repository.

    Returns
    -------
    dict
        Theme name -> colours.
    """
    base = {
        "light": {
            "bg": "#F6F8FA",
            "ink": "#0B1B2B",
            "muted": "#5B6B7B",
            "line": "#D8DEE4",
            "card": "#FFFFFF",
        },
        "dark": {
            "bg": "#0D1117",
            "ink": "#E6EDF3",
            "muted": "#9BA7B4",
            "line": "#30363D",
            "card": "#161B22",
        },
    }
    for i, name in enumerate(("light", "dark")):
        base[name]["accent"] = ACCENT[i]
        base[name]["second"] = SECOND[i]
    return base


def setup():
    """Fix the backend, the font list and the SVG hash salt, so the output does not vary."""
    matplotlib.use("Agg")
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    fonts = globals().get("FONTS", ["DejaVu Sans"])
    plt.rcParams.update({"font.family": fonts, "svg.fonttype": "path", "svg.hashsalt": REPO})


def localize(value, lang):
    """Write a number in the format of one language.

    Parameters
    ----------
    value : str
        The number as English writes it (``,`` for thousands, ``.`` for decimals).
    lang : str
        Language key of ``LANGS``.

    Returns
    -------
    str
        The same number with the separators of ``lang``.
    """
    if LANGS[lang]["dec"] == ".":
        return value
    return value.translate(str.maketrans({",": ".", ".": ","}))


class Canvas:
    """A figure whose axes span the whole canvas in points, drawn from the left or the right.

    With ``rtl`` true every x coordinate is mirrored and the horizontal alignment flips, so one
    layout serves Hebrew too.

    Parameters
    ----------
    width, height : int
        Canvas size in points (one unit is one point, so font sizes share the scale).
    color : str
        Background colour.
    rtl : bool
        Draw mirrored, right to left.
    """

    def __init__(self, width, height, color, rtl=False):
        """Create the figure and its full-canvas axes (see the class docstring)."""
        self.fig = plt.figure(figsize=(width / 72, height / 72), facecolor=color)
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        self.ax.set_xlim(0, width)
        self.ax.set_ylim(0, height)
        self.ax.axis("off")
        self.width, self.rtl = width, rtl

    def _x(self, x, w=0):
        """Return the left edge of a box that starts at ``x`` in the left-to-right layout."""
        return self.width - x - w if self.rtl else x

    def box(self, x, y, w, h, radius, **kw):
        """Draw a rounded rectangle, mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Lower-left corner in the left-to-right layout.
        w, h : float
            Width and height.
        radius : float
            Corner radius.
        **kw
            Passed to ``FancyBboxPatch``.
        """
        style = f"round,pad=0,rounding_size={radius}"
        self.ax.add_patch(FancyBboxPatch((self._x(x, w), y), w, h, boxstyle=style, **kw))

    def rect(self, x, y, w, h, **kw):
        """Draw a plain rectangle, mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Lower-left corner in the left-to-right layout.
        w, h : float
            Width and height.
        **kw
            Passed to ``Rectangle``.
        """
        self.ax.add_patch(Rectangle((self._x(x, w), y), w, h, **kw))

    def dot(self, x, y, r, **kw):
        """Draw a circle centred at (x, y), mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Centre in the left-to-right layout.
        r : float
            Radius.
        **kw
            Passed to ``Circle``.
        """
        self.ax.add_patch(Circle((self._x(x), y), r, **kw))

    def text(self, x, y, s, maxw=None, ha="left", **kw):
        """Write ``s`` at (x, y); shrink the font if it is wider than ``maxw`` points.

        Parameters
        ----------
        x, y : float
            Anchor point in the left-to-right layout.
        s : str
            Text.
        maxw : float, optional
            Maximum width in points; translations differ in length and must not overflow.
        ha : str
            Horizontal alignment (``left``, ``right`` or ``center``), flipped when ``rtl``.
        **kw
            Passed to ``Axes.text``.
        """
        if self.rtl:
            x, ha = self.width - x, {"left": "right", "right": "left"}.get(ha, ha)
        t = self.ax.text(x, y, s, ha=ha, **kw)
        if maxw:
            width = t.get_window_extent(self.fig.canvas.get_renderer()).width * 72 / self.fig.dpi
            if width > maxw:
                factor = maxw / width * 0.98
                t.set_fontsize(t.get_fontsize() * factor)
                if factor < 0.9:
                    print(f"warning: text shrunk to {factor:.0%}: {s!r}")

    def save(self, path, color):
        """Write the SVG with no date in its metadata and close the figure.

        Parameters
        ----------
        path : pathlib.Path
            Output file.
        color : str
            Background colour.
        """
        self.fig.savefig(path, facecolor=color, metadata={"Date": None})
        plt.close(self.fig)


def stem(piece, lang, theme):
    """Name one brand picture: English keeps ``<piece>-<theme>.svg``, the others add the language.

    Parameters
    ----------
    piece : str
        ``banner`` or ``cards``.
    lang : str
        Language key of ``LANGS``.
    theme : str
        ``light`` or ``dark``.

    Returns
    -------
    pathlib.Path
        The output path.
    """
    return OUT / (f"{piece}-{theme}.svg" if lang == "en" else f"{piece}-{lang}-{theme}.svg")


def banner(lang, theme, t, nums):
    """Draw the README banner: kicker, two-line title, thesis, subtitle and one headline number.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.
    theme : str
        Theme name, used in the file name.
    t : dict
        Theme colours.
    nums : dict
        Output of ``numbers()``.
    """
    L = LANGS[lang]
    c = Canvas(1280, 320, t["bg"], L["rtl"])
    c.rect(0, 312, 1280, 8, fc=t["accent"], ec="none")
    mark(c, t, 64, 268)
    c.text(150, 266, L["kicker"], maxw=700, color=t["muted"], fontsize=13, va="center")
    hero = nums.get("hero")
    wide = 820 if hero else 1150
    bold = {"color": t["ink"], "fontsize": 40, "fontweight": "bold"}
    c.text(64, 206, L["title"][0], maxw=wide, **bold)
    c.text(64, 150, L["title"][1], maxw=wide, **bold)
    c.text(64, 92, L["thesis"], maxw=wide, color=t["accent"], fontsize=17)
    c.text(64, 52, L["sub"].format(**nums["sub"]), maxw=wide, color=t["muted"], fontsize=13)
    if hero:
        c.box(930, 52, 286, 216, 10, fc=t["card"], ec=t["line"], lw=1)
        c.text(954, 196, hero["value"], maxw=240, color=t["accent"], fontsize=54, fontweight="bold")
        c.text(954, 150, L["hero"], maxw=240, color=t["ink"], fontsize=14, va="top")
        if hero.get("bar") is not None:
            c.box(954, 72, 238, 14, 4, fc=t["line"], ec="none")
            c.box(954, 72, max(238 * hero["bar"], 8), 14, 4, fc=t["accent"], ec="none")
    c.save(stem("banner", lang, theme), t["bg"])


def cards(lang, theme, t, nums):
    """Draw the row of finding cards: a number, what it counts and a short reading.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.
    theme : str
        Theme name, used in the file name.
    t : dict
        Theme colours.
    nums : dict
        Output of ``numbers()``.
    """
    L = LANGS[lang]
    n = len(L["cards"])
    gap, margin = 20, 30
    w = (1280 - 2 * margin - gap * (n - 1)) / n
    c = Canvas(1280, 300, t["bg"], L["rtl"])
    for i, ((label, note), card) in enumerate(zip(L["cards"], nums["cards"], strict=True)):
        x = margin + i * (w + gap)
        c.box(x, 24, w, 252, 10, fc=t["card"], ec=t["line"], lw=1)
        c.rect(x + 22, 246, 36, 4, fc=t["accent"] if i % 2 == 0 else t["second"], ec="none")
        c.text(x + 22, 222, label, maxw=w - 44, color=t["muted"], fontsize=12, va="center")
        c.text(x + 22, 160, card["value"], maxw=w - 44, color=t["ink"], fontsize=46, fontweight="bold")
        if card.get("bar") is not None:
            c.box(x + 22, 128, w - 44, 10, 3, fc=t["line"], ec="none")
            c.box(x + 22, 128, max((w - 44) * card["bar"], 6), 10, 3, fc=t["accent"], ec="none")
        note = note.format(**card.get("fmt", {}))
        c.text(x + 22, 108, note, maxw=w - 44, color=t["ink"], fontsize=13, va="top", linespacing=1.4)
    c.save(stem("cards", lang, theme), t["bg"])


def main():
    """Draw every banner and every card row, in every language, light and dark."""
    setup()
    nums_by_lang = {lang: numbers(lang) for lang in LANGS}
    for lang in LANGS:
        for theme, t in themes().items():
            banner(lang, theme, t, nums_by_lang[lang])
            if globals().get("CARDS", True):
                cards(lang, theme, t, nums_by_lang[lang])
    write_sheet = globals().get("sheet")
    if write_sheet:
        write_sheet()
    per_language = 4 if globals().get("CARDS", True) else 2
    print(f"drew {len(LANGS) * per_language} pictures in {OUT}")


if __name__ == "__main__":
    main()
