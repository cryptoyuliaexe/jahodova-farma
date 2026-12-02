"""
Jahodová farma – výpočtová logika (bez grafického rozhrania).

Tento súbor používa main.py (okno v Tkinter) aj gui.py z Figmy,
preto je logika oddelená od grafiky.
"""
import numpy as np

# Konštanty farmy
POCET_ZAHONOV = 60          # počet hodnôt v poli (zadanie: minimálne 50)
MIN_VYNOS_KG = 20           # najmenší možný výnos jedného záhonu za sezónu (kg)
MAX_VYNOS_KG = 80           # najväčší možný výnos jedného záhonu za sezónu (kg)
CENA_ZA_KG = 4.50           # predvolená predajná cena jahôd (€/kg)


def generuj_vynosy(pocet=POCET_ZAHONOV, minimum=MIN_VYNOS_KG, maximum=MAX_VYNOS_KG):
    """1. Pole vstupných hodnôt – náhodný výnos (kg) pre každý záhon."""
    # +1, pretože horná hranica v randint sa do výsledku nezapočíta
    return np.random.randint(minimum, maximum + 1, pocet)


def statistika(vynosy):
    """2. Práca s poľom – zoradenie, súčet, priemer, minimum, maximum."""
    return {
        "zoradene": np.sort(vynosy),           # od najmenšej po najväčšiu
        "spolu": int(np.sum(vynosy)),
        "priemer": float(np.mean(vynosy)),
        "minimum": int(np.min(vynosy)),
        "maximum": int(np.max(vynosy)),
        "najlepsi_zahon": int(np.argmax(vynosy)) + 1,   # číslovanie od 1
    }


def trzba(vynos_kg, cena_za_kg=CENA_ZA_KG):
    """3. Výpočet podľa vzorca:  Tržba (€) = výnos (kg) × cena (€/kg).

    Funguje pre jedno číslo aj pre celé pole (vďaka NumPy).
    """
    return np.round(np.asarray(vynos_kg) * cena_za_kg, 2)


def nacitaj_kladne_cislo(text, nazov):
    """Kontrola vstupu z GUI: pole nesmie byť prázdne a musí obsahovať kladné číslo."""
    text = text.strip().replace(",", ".")      # povolíme aj desatinnú čiarku
    if not text:
        raise ValueError(f"Pole '{nazov}' je prázdne.")
    try:
        cislo = float(text)
    except ValueError:
        raise ValueError(f"'{text}' nie je číslo (pole '{nazov}').")
    if cislo < 0:
        raise ValueError(f"Hodnota v poli '{nazov}' nesmie byť záporná.")
    return cislo


if __name__ == "__main__":
    # Rýchly test v konzole bez GUI
    v = generuj_vynosy()
    s = statistika(v)
    print("Výnosy (kg):", v)
    print("Zoradené:", s["zoradene"])
    print(f"Spolu {s['spolu']} kg, priemer {s['priemer']:.2f} kg, "
          f"min {s['minimum']} kg, max {s['maximum']} kg")
    print("Tržby (€):", trzba(v))
