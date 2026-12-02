"""
Generátor dizajnu okna pre Figmu (SVG).

Výstup jahodova_farma.svg sa vloží do Figmy (Ctrl+V) a Tkinter Designer
z neho vygeneruje gui.py. Názvy vrstiev (id) sú tie, ktoré Tkinter Designer pozná:
  Image    – celé pozadie s jahodami (exportuje sa ako jeden obrázok)
  Button   – tlačidlá
  TextBox  – jednoriadkové vstupné pole (Entry)
  TextArea – viacriadkové pole (Text)
"""
import math
import random
from pathlib import Path

from matplotlib.path import Path as MplPath

W, H = 1000, 760
random.seed(7)  # vždy rovnaký dizajn

# ------------------------------------------------------------- rozloženie ---
LAVA_KARTA = (20, 100, 610, 220)       # x, y, šírka, výška
PRAVA_KARTA = (645, 100, 335, 220)
GRAF_KARTA = (20, 335, 960, 410)

BTN_GENEROVAT = (40, 142, 170, 40)
TB_CENA = (305, 144, 80, 36)
BTN_PREPOCITAT = (400, 142, 120, 40)
TA_STATISTIKA = (40, 194, 570, 112)

TB_KG = (665, 168, 295, 38)
BTN_VYPOCITAT = (665, 216, 295, 42)
VYSLEDOK = (665, 270, 295, 38)         # sem príde skutočný tk.Label

# --------------------------------------------------------------- jahoda ---
# Telo jahody v lokálnych súradniciach 100 × 120 (stopka hore, špička dole)
TELO = "M50,118 C28,112 4,86 3,56 C2,32 20,20 50,24 C80,20 98,32 97,56 C96,86 72,112 50,118 Z"
_telo_path = MplPath([(50, 118), (28, 112), (4, 86), (3, 56), (2, 32), (20, 20), (50, 24),
                      (80, 20), (98, 32), (97, 56), (96, 86), (72, 112), (50, 118)],
                     [MplPath.MOVETO] + [MplPath.CURVE4] * 12)


def semienka():
    """Semienka v pravidelnej mriežke, posunuté v každom druhom riadku."""
    out = []
    y = 40
    riadok = 0
    while y < 110:
        posun = 5.5 if riadok % 2 else 0
        x = 8 + posun
        while x < 95:
            if _telo_path.contains_point((x, y), radius=-7):
                uhol = (x - 50) * 0.7
                out.append(
                    f'<ellipse cx="{x:.1f}" cy="{y + 0.8:.1f}" rx="1.9" ry="2.9" fill="#9F1239" '
                    f'opacity="0.55" transform="rotate({uhol:.1f} {x:.1f} {y + 0.8:.1f})"/>'
                    f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="1.4" ry="2.4" fill="url(#semienko)" '
                    f'transform="rotate({uhol:.1f} {x:.1f} {y:.1f})"/>')
            x += 11
        y += 10
        riadok += 1
    return "".join(out)


SEMIENKA = semienka()


def lister(uhol, dlzka, sirka):
    """Jeden zelený lístok kalicha vychádzajúci zo stredu (50, 24)."""
    a = math.radians(uhol)
    cx, cy = 50, 24
    tx, ty = cx + math.cos(a) * dlzka, cy + math.sin(a) * dlzka
    nx, ny = -math.sin(a) * sirka, math.cos(a) * sirka
    mx, my = cx + math.cos(a) * dlzka * 0.5, cy + math.sin(a) * dlzka * 0.5
    return (f'<path d="M{cx},{cy} Q{mx + nx:.1f},{my + ny:.1f} {tx:.1f},{ty:.1f} '
            f'Q{mx - nx:.1f},{my - ny:.1f} {cx},{cy} Z" fill="url(#list)" '
            f'stroke="#14532D" stroke-width="0.6" stroke-opacity="0.5"/>')


KALICH = "".join(lister(u, d, s) for u, d, s in [
    (200, 30, 8), (160, 30, 8), (235, 22, 7), (125, 24, 7), (20, 30, 8),
    (-20, 30, 8), (305, 22, 7), (55, 24, 7), (90, 16, 6)])


def jahoda(cx, cy, mierka=1.0, uhol=0, priehladnost=1.0, tien=True):
    """Celá jahoda so stredom v (cx, cy)."""
    t = (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({uhol}) scale({mierka}) '
         f'translate(-50,-62)" opacity="{priehladnost}">')
    if tien:
        t += '<ellipse cx="54" cy="116" rx="30" ry="6" fill="#4C0519" opacity="0.18"/>'
    t += f'<path d="{TELO}" fill="url(#telo)"/>'
    t += f'<path d="{TELO}" fill="url(#lesk)"/>'
    t += SEMIENKA
    t += ('<ellipse cx="30" cy="52" rx="7" ry="15" fill="#FFFFFF" opacity="0.35" '
          'transform="rotate(20 30 52)"/>')
    t += KALICH
    t += ('<path d="M50,24 C50,16 53,9 58,4" fill="none" stroke="#166534" '
          'stroke-width="4" stroke-linecap="round"/>')
    t += '</g>'
    return t


def kvet(cx, cy, mierka=1.0, priehladnost=1.0):
    """Biely jahodový kvet s 5 lupeňmi."""
    t = f'<g transform="translate({cx},{cy}) scale({mierka})" opacity="{priehladnost}">'
    for i in range(5):
        u = i * 72
        t += (f'<ellipse cx="0" cy="-11" rx="8" ry="11" fill="#FFFFFF" stroke="#FBCFE8" '
              f'stroke-width="0.8" transform="rotate({u})"/>')
    t += '<circle cx="0" cy="0" r="6" fill="#FACC15"/><circle cx="0" cy="0" r="3" fill="#EAB308"/>'
    return t + '</g>'


def list_rastliny(cx, cy, mierka=1.0, uhol=0, priehladnost=1.0):
    """Zúbkovaný list jahody (trojlist)."""
    def listok(rot):
        return (f'<path d="M0,0 C-14,-10 -16,-34 0,-46 C16,-34 14,-10 0,0 Z" fill="url(#list)" '
                f'stroke="#14532D" stroke-width="0.8" stroke-opacity="0.4" transform="rotate({rot})"/>'
                f'<path d="M0,-2 L0,-42" stroke="#14532D" stroke-width="0.8" opacity="0.4" '
                f'transform="rotate({rot})"/>')
    t = (f'<g transform="translate({cx},{cy}) rotate({uhol}) scale({mierka})" '
         f'opacity="{priehladnost}">')
    t += listok(-50) + listok(50) + listok(0)
    t += '<path d="M0,0 L0,26" stroke="#166534" stroke-width="3" stroke-linecap="round"/>'
    return t + '</g>'


# ---------------------------------------------------------------- karty ---
def karta(x, y, w, h):
    return (f'<rect x="{x}" y="{y + 6}" width="{w}" height="{h}" rx="18" fill="#9F1239" opacity="0.08"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#FFFFFF" opacity="0.92" '
            f'stroke="#FBCFE8" stroke-width="1.2"/>')


def text(x, y, obsah, velkost=14, farba="#4A1D2A", hrubka="normal", font="Poppins, Segoe UI, sans-serif", kotva="start"):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{velkost}" '
            f'font-weight="{hrubka}" fill="{farba}" text-anchor="{kotva}">{obsah}</text>')


def tlacidlo(rect, popis, gradient, farba_textu="#FFFFFF"):
    x, y, w, h = rect
    return (f'<g id="Button">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{gradient}"/>'
            f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="{h / 2 - 2}" rx="{h / 2 - 2}" '
            f'fill="#FFFFFF" opacity="0.14"/>'
            + text(x + w / 2, y + h / 2 + 5, popis, 14, farba_textu, "600", kotva="middle")
            + '</g>')


def pole(rect, nazov):
    x, y, w, h = rect
    return (f'<rect id="{nazov}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10" '
            f'fill="#FFFFFF" stroke="#F9A8D4" stroke-width="1.4"/>')


# ----------------------------------------------------------------- defs ---
DEFS = """
<defs>
  <linearGradient id="pozadie" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFF8F3"/>
    <stop offset="0.55" stop-color="#FFEFF1"/>
    <stop offset="1" stop-color="#FFDDE4"/>
  </linearGradient>
  <radialGradient id="telo" cx="0.38" cy="0.42" r="0.7">
    <stop offset="0" stop-color="#FF6B6B"/>
    <stop offset="0.45" stop-color="#E11D48"/>
    <stop offset="1" stop-color="#881337"/>
  </radialGradient>
  <linearGradient id="lesk" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.18"/>
    <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0"/>
    <stop offset="1" stop-color="#4C0519" stop-opacity="0.25"/>
  </linearGradient>
  <radialGradient id="semienko" cx="0.4" cy="0.35" r="0.8">
    <stop offset="0" stop-color="#FFF7C2"/>
    <stop offset="1" stop-color="#E9B949"/>
  </radialGradient>
  <linearGradient id="list" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#4ADE80"/>
    <stop offset="1" stop-color="#15803D"/>
  </linearGradient>
  <linearGradient id="zelene" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#22C55E"/>
    <stop offset="1" stop-color="#15803D"/>
  </linearGradient>
  <linearGradient id="cervene" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#F43F5E"/>
    <stop offset="1" stop-color="#BE123C"/>
  </linearGradient>
  <linearGradient id="ruzove" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFF1F2"/>
    <stop offset="1" stop-color="#FFE4E6"/>
  </linearGradient>
</defs>
"""


def pozadie():
    """Skupina 'Image' – všetko, čo je len na ozdobu, ako jeden obrázok."""
    g = ['<g id="Image">', f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#pozadie)"/>']

    # jemný vzor veľkých vyblednutých jahôd v pozadí
    for cx, cy, m, u in [(120, 430, 1.3, -25), (330, 640, 1.1, 15), (560, 470, 1.4, 30),
                         (790, 640, 1.2, -15), (900, 420, 1.0, 20), (470, 200, 0.9, -10),
                         (820, 230, 0.9, 25), (180, 200, 0.8, 10)]:
        g.append(jahoda(cx, cy, m, u, priehladnost=0.10, tien=False))

    # karty
    g += [karta(*LAVA_KARTA), karta(*PRAVA_KARTA), karta(*GRAF_KARTA)]

    # hlavička
    g.append(list_rastliny(40, 70, 0.75, -35))
    g.append(jahoda(52, 52, 0.48, -18))
    g.append(text(92, 55, "Jahodová farma", 34, "#9F1239", "bold", "Playfair Display, Georgia, serif"))
    g.append(text(94, 82, "Výnos a tržba zo 60 záhonov · simulácia sezóny", 13, "#7C4A55"))

    g.append(list_rastliny(745, 72, 0.8, -60))
    g.append(list_rastliny(968, 78, 0.6, 15))
    g.append(kvet(705, 32, 0.9))
    g.append(kvet(970, 22, 0.6))
    g.append(jahoda(800, 52, 0.55, 22))
    g.append(jahoda(870, 50, 0.7, -12))
    g.append(jahoda(935, 58, 0.5, 28))

    # popisy v kartách
    g.append(text(40, 130, "Pole hodnôt", 16, "#9F1239", "600"))
    g.append(text(160, 130, "60 náhodných výnosov (kg) · zoradenie · priemer · min · max", 11, "#9A6B75"))
    g.append(text(232, 167, "Cena €/kg", 12, "#7C4A55"))
    g.append(text(665, 130, "Kalkulačka tržby", 16, "#9F1239", "600"))
    g.append(text(665, 158, "Výnos (kg)", 12, "#7C4A55"))
    g.append(text(960, 158, "Tržba = výnos × cena", 11, "#9A6B75", kotva="end"))

    # podklad pre výsledok (tk.Label)
    x, y, w, h = VYSLEDOK
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFE4E6"/>')

    g.append('</g>')
    return "".join(g)


def svg():
    casti = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}">',
        DEFS,
        pozadie(),
        tlacidlo(BTN_GENEROVAT, "Vygenerovať dáta", "url(#zelene)"),
        pole(TB_CENA, "TextBox"),
        tlacidlo(BTN_PREPOCITAT, "Prepočítať", "url(#ruzove)", "#BE123C"),
        pole(TA_STATISTIKA, "TextArea"),
        pole(TB_KG, "TextBox"),
        tlacidlo(BTN_VYPOCITAT, "Vypočítať tržbu", "url(#cervene)"),
        '</svg>',
    ]
    return "\n".join(casti)


if __name__ == "__main__":
    cesta = Path(__file__).with_name("jahodova_farma.svg")
    cesta.write_text(svg(), encoding="utf-8")
    print("Uložené:", cesta)
