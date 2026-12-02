# Jahodová farma – výnos a tržba

Semestrálne zadanie z Pythonu (Programovacie techniky). Aplikácia simuluje výnos
jahôd zo 60 záhonov a počíta tržbu z ich predaja. Grafické rozhranie je navrhnuté
vo **Figme** a do Pythonu prevedené nástrojom **Tkinter Designer**.

## Čo aplikácia robí

| Časť zadania | Riešenie |
|---|---|
| **Pole vstupných hodnôt** | 60 náhodných výnosov záhonov (20 – 80 kg), `numpy.random.randint` |
| **Práca s poľom** | zoradenie od najmenšej po najväčšiu, súčet, priemer, minimum, maximum, najlepší záhon |
| **Výpočet** | `Tržba (€) = výnos (kg) × cena (€/kg)`, predvolená cena 4,50 €/kg |
| **Graf** | v jednom grafe pôvodné hodnoty (kg) aj vypočítané (€), možnosť zoradiť |
| **GUI (Figma + Tkinter)** | 3 tlačidlá, 2 vstupné polia (Entry), Label s výsledkom, kalkulačka tržby pre ľubovoľné číslo |
| **Kontrola vstupov** | prázdne pole, text namiesto čísla, záporné číslo → chybové hlásenie |
| **Kompilácia** | `JahodovaFarma.exe` cez PyInstaller, beží aj bez nainštalovaného Pythonu |

## Súbory

| Súbor | Popis |
|---|---|
| `main.py` | hlavná aplikácia – okno z Figmy + funkcie tlačidiel + graf |
| `logika.py` | generovanie poľa, štatistika, vzorec, kontrola vstupov |
| `assets/frame0/` | obrázky prvkov okna (pozadie, tlačidlá, polia) |
| `figma_gui/build/gui.py` | pôvodný kód vygenerovaný Tkinter Designerom |
| `figma/jahodova_farma.svg` | dizajn okna vložený do Figmy |
| `figma/generuj_dizajn.py` | skript, ktorý dizajn (SVG) vytvoril |
| `figma/renderuj_obrazky.py` | vykreslenie obrázkov prvkov (pozri poznámku nižšie) |
| `main_tkinter.py` | prvá verzia okna v čistom Tkinter (bez Figmy) |

## Postup s Figmou

1. Dizajn okna (`figma/jahodova_farma.svg`) vložený do Figmy ako Frame 1000 × 760.
2. Vrstvy pomenované podľa Tkinter Designer: `Image` (pozadie s jahodami),
   `Button` (3 tlačidlá), `TextBox` (cena, výnos), `TextArea` (štatistika).
3. Vo Figme vytvorený osobný token (iba *File content: read*).
4. Generovanie kódu:
   ```
   pip install tkdesigner
   tkdesigner <odkaz_na_figma_subor> <token> -o figma_gui
   ```
5. Do vygenerovaného kódu doplnené funkcie tlačidiel, `Label` s výsledkom
   a graf Matplotlib → `main.py`.

**Poznámka:** bezplatný Figma účet (Starter) má veľmi prísny limit na export
obrázkov cez API a po niekoľkých pokusoch ho Figma zablokovala na niekoľko dní.
Rozloženie prvkov (pozície, rozmery) Tkinter Designer zobral z Figmy,
obrázky prvkov boli vykreslené lokálne z toho istého dizajnu (`renderuj_obrazky.py`).
Tkinter Designer bolo tiež potrebné upraviť pre Python 3.15 / Pillow 13
(`Image.ANTIALIAS` → `Image.LANCZOS`, nový formát odkazu `figma.com/design/...`).

## Spustenie zo zdrojového kódu

```
pip install numpy matplotlib
python main.py
```

## Vytvorenie .exe

```
pip install pyinstaller
python -m PyInstaller --onefile --windowed --name JahodovaFarma --add-data "assets;assets" main.py
```

Výsledný súbor je v priečinku `dist/JahodovaFarma.exe`.
