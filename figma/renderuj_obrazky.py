"""
Vykreslí obrázky prvkov (pozadie, tlačidlá, polia) z dizajnu lokálne.

Prečo: bezplatný Figma účet (Starter) má veľmi prísny limit na export
obrázkov cez API. Tkinter Designer preto berie z Figmy rozloženie prvkov
a obrázky si vezme z priečinka figma/obrazky (rovnaký dizajn, rovnaké mená
súborov, aké by vytvoril Tkinter Designer).

Používa Microsoft Edge v režime bez okna (headless) + Pillow na orezanie.
"""
import subprocess
import tempfile
import time
from pathlib import Path

from PIL import Image

import generuj_dizajn as d

PRIECINOK = Path(__file__).with_name("obrazky")
EDGE = next(p for p in [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
] if p.exists())

# Poradie a mená presne podľa Tkinter Designer:
#   image_N.png, button_N.png, entry_N.png (TextBox aj TextArea spolu)
PRVKY = [
    ("image_1.png", d.pozadie(), (0, 0, d.W, d.H)),
    ("button_1.png", d.tlacidlo(d.BTN_GENEROVAT, "Vygenerovať dáta", "url(#zelene)"), d.BTN_GENEROVAT),
    ("entry_1.png", d.pole(d.TB_CENA, "TextBox"), d.TB_CENA),
    ("button_2.png", d.tlacidlo(d.BTN_PREPOCITAT, "Prepočítať", "url(#ruzove)", "#BE123C"), d.BTN_PREPOCITAT),
    ("entry_2.png", d.pole(d.TA_STATISTIKA, "TextArea"), d.TA_STATISTIKA),
    ("entry_3.png", d.pole(d.TB_KG, "TextBox"), d.TB_KG),
    ("button_3.png", d.tlacidlo(d.BTN_VYPOCITAT, "Vypočítať tržbu", "url(#cervene)"), d.BTN_VYPOCITAT),
]


def vykresli(nazov, obsah, rect, tmp):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{d.W}" height="{d.H}" '
           f'viewBox="0 0 {d.W} {d.H}">{d.DEFS}{obsah}</svg>')
    svg_subor = tmp / (nazov + ".svg")
    png_subor = tmp / nazov
    svg_subor.write_text(svg, encoding="utf-8")
    subprocess.run([
        str(EDGE), "--headless=new", "--disable-gpu", "--hide-scrollbars",
        f"--user-data-dir={tmp / 'profil'}", "--force-device-scale-factor=1", "--default-background-color=00000000",
        f"--window-size={d.W},{d.H}", f"--screenshot={png_subor}", svg_subor.as_uri(),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    # Edge môže súbor dopísať až chvíľu po skončení príkazu
    for _ in range(100):
        if png_subor.exists() and png_subor.stat().st_size > 0:
            time.sleep(0.3)
            break
        time.sleep(0.2)
    x, y, w, h = (round(v) for v in rect)
    Image.open(png_subor).convert("RGBA").crop((x, y, x + w, y + h)).save(PRIECINOK / nazov)
    print("  ", nazov, f"{w}x{h}")


if __name__ == "__main__":
    PRIECINOK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        for nazov, obsah, rect in PRVKY:
            vykresli(nazov, obsah, rect, Path(t))
    print("Hotovo:", PRIECINOK)
