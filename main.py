"""
Jahodová farma – grafické rozhranie z Figmy (Tkinter Designer) + výpočty.

Postup:
  1. Dizajn okna vo Figme (vrstvy Image, Button, TextBox, TextArea).
  2. Tkinter Designer z neho vygeneroval kód (figma_gui/build/gui.py).
  3. Do vygenerovaného kódu sú doplnené funkcie tlačidiel, Label s výsledkom
     a graf Matplotlib. Výpočty sú v súbore logika.py.

Časti označené "VYGENEROVANÉ" pochádzajú z Tkinter Designer,
časti "DOPLNENÉ" sú dopísané ručne.
"""
import sys
from pathlib import Path

from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage, Label, Checkbutton, BooleanVar
from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import logika

# DOPLNENÉ: cesta k obrázkom funguje aj v .exe (PyInstaller ich rozbalí do sys._MEIPASS)
ZAKLAD = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
ASSETS_PATH = ZAKLAD / "assets" / "frame0"


def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)


# Farby z dizajnu vo Figme
KARTA = "#FEFCFC"        # farba bielych kariet pod tlačidlami
JAHODOVA = "#E11D48"
TMAVA_JAHODOVA = "#9F1239"
ZELENA = "#16A34A"
RUZOVA = "#FFE4E6"

# Aktuálne pole výnosov
vynosy = logika.generuj_vynosy()


# =============================================================== FUNKCIE ===
# DOPLNENÉ: funkcie, ktoré sa volajú po stlačení tlačidiel

def nacitaj_cenu():
    try:
        return logika.nacitaj_kladne_cislo(entry_1.get(), "Cena €/kg")
    except ValueError as chyba:
        messagebox.showerror("Chybný vstup", str(chyba))
        return None


def vypis_statistiku(cena):
    """Výsledky práce s poľom do viacriadkového poľa (TextArea z Figmy)."""
    s = logika.statistika(vynosy)
    trzby = logika.trzba(vynosy, cena)
    riadky = [
        f"Počet záhonov: {len(vynosy)}      Celkový výnos: {s['spolu']} kg",
        f"Priemer: {s['priemer']:.2f} kg      Min: {s['minimum']} kg      Max: {s['maximum']} kg",
        f"Najlepší záhon: č. {s['najlepsi_zahon']}      "
        f"Celková tržba: {trzby.sum():.2f} € (pri {cena:.2f} €/kg)",
        "Zoradené (kg): " + " ".join(str(x) for x in s["zoradene"]),
    ]
    entry_2.config(state="normal")
    entry_2.delete("1.0", "end")
    entry_2.insert("end", "\n".join(riadky))
    entry_2.config(state="disabled")


def nakresli_graf(cena):
    """V jednom grafe pôvodné hodnoty (kg) aj vypočítané hodnoty (€)."""
    if zoradit.get():
        data = logika.statistika(vynosy)["zoradene"]
        popis_x = "Záhony (zoradené podľa výnosu)"
    else:
        data = vynosy
        popis_x = "Číslo záhonu"
    trzby = logika.trzba(data, cena)
    x = range(1, len(data) + 1)

    ax.clear()
    ax.plot(x, data, color=ZELENA, marker="o", markersize=3, linewidth=1.6,
            label="Výnos (kg) – pôvodné hodnoty")
    ax.plot(x, trzby, color=JAHODOVA, marker="s", markersize=3, linewidth=1.6,
            linestyle="--", label="Tržba (€) – vypočítané hodnoty")
    ax.axhline(data.mean(), color=ZELENA, linewidth=0.8, linestyle=":",
               label=f"Priemerný výnos {data.mean():.1f} kg")
    ax.set_title(f"Výnos a tržba záhonov  (Tržba = výnos × {cena:.2f} €/kg)",
                 color=TMAVA_JAHODOVA, fontsize=11, fontweight="bold", pad=24)
    ax.set_xlabel(popis_x, color="#7C4A55")
    ax.set_ylabel("Hodnota (kg / €)", color="#7C4A55")
    ax.grid(True, alpha=0.25)
    for strana in ("top", "right"):
        ax.spines[strana].set_visible(False)
    # legenda nad grafom, aby neprekrývala krivky
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, fontsize=8, frameon=False)
    fig.tight_layout()
    graf.draw()


def prepocitaj():
    """Tlačidlo 'Prepočítať' – nová cena pre celé pole."""
    cena = nacitaj_cenu()
    if cena is not None:
        vypis_statistiku(cena)
        nakresli_graf(cena)


def nove_data():
    """Tlačidlo 'Vygenerovať dáta' – nové náhodné pole výnosov."""
    global vynosy
    vynosy = logika.generuj_vynosy()
    prepocitaj()


def kalkulacka():
    """Tlačidlo 'Vypočítať tržbu' – výpočet vzorca pre ľubovoľné číslo."""
    try:
        kg = logika.nacitaj_kladne_cislo(entry_3.get(), "Výnos (kg)")
    except ValueError as chyba:
        messagebox.showerror("Chybný vstup", str(chyba))
        return
    cena = nacitaj_cenu()
    if cena is not None:
        vysledok.config(text=f"{kg:g} kg × {cena:.2f} €/kg = {logika.trzba(kg, cena):.2f} €")


# =========================================================== HLAVNÉ OKNO ===
# VYGENEROVANÉ Tkinter Designer (upravené: názov okna, ikony príkazov, odsadenia polí)

window = Tk()
window.title("Jahodová farma – výnos a tržba")
window.geometry("1000x760")
window.configure(bg="#FFFFFF")

canvas = Canvas(
    window,
    bg="#FFFFFF",
    height=760,
    width=1000,
    bd=0,
    highlightthickness=0,
    relief="ridge"
)
canvas.place(x=0, y=0)

# Pozadie s jahodami (vrstva Image)
image_image_1 = PhotoImage(file=relative_to_assets("image_1.png"))
image_1 = canvas.create_image(500.0, 380.0, image=image_image_1)

# Tlačidlo "Vygenerovať dáta" (Button)
button_image_1 = PhotoImage(file=relative_to_assets("button_1.png"))
button_1 = Button(
    image=button_image_1,
    borderwidth=0,
    highlightthickness=0,
    command=nove_data,                       # DOPLNENÉ
    relief="flat",
    bg=KARTA, activebackground=KARTA, cursor="hand2"
)
button_1.place(x=40.0, y=142.0, width=170.0, height=40.0)

# Pole "Cena €/kg" (TextBox -> Entry)
entry_image_1 = PhotoImage(file=relative_to_assets("entry_1.png"))
entry_bg_1 = canvas.create_image(345.0, 162.0, image=entry_image_1)
entry_1 = Entry(
    bd=0,
    bg="#FFFFFF",
    fg="#4A1D2A",
    highlightthickness=0,
    font=("Segoe UI", 11),
    justify="center"
)
entry_1.place(x=311.0, y=148.0, width=68.0, height=28.0)
entry_1.insert(0, f"{logika.CENA_ZA_KG:.2f}")
entry_1.bind("<Return>", lambda e: prepocitaj())

# Tlačidlo "Prepočítať" (Button)
button_image_2 = PhotoImage(file=relative_to_assets("button_2.png"))
button_2 = Button(
    image=button_image_2,
    borderwidth=0,
    highlightthickness=0,
    command=prepocitaj,                      # DOPLNENÉ
    relief="flat",
    bg=KARTA, activebackground=KARTA, cursor="hand2"
)
button_2.place(x=400.0, y=142.0, width=120.0, height=40.0)

# Štatistika (TextArea -> Text)
entry_image_2 = PhotoImage(file=relative_to_assets("entry_2.png"))
entry_bg_2 = canvas.create_image(325.0, 250.0, image=entry_image_2)
entry_2 = Text(
    bd=0,
    bg="#FFFFFF",
    fg="#4A1D2A",
    highlightthickness=0,
    font=("Consolas", 9),
    wrap="word"
)
entry_2.place(x=50.0, y=200.0, width=550.0, height=100.0)

# Pole "Výnos (kg)" pre kalkulačku (TextBox -> Entry)
entry_image_3 = PhotoImage(file=relative_to_assets("entry_3.png"))
entry_bg_3 = canvas.create_image(812.5, 187.0, image=entry_image_3)
entry_3 = Entry(
    bd=0,
    bg="#FFFFFF",
    fg="#4A1D2A",
    highlightthickness=0,
    font=("Segoe UI", 12)
)
entry_3.place(x=677.0, y=173.0, width=271.0, height=28.0)
entry_3.bind("<Return>", lambda e: kalkulacka())

# Tlačidlo "Vypočítať tržbu" (Button)
button_image_3 = PhotoImage(file=relative_to_assets("button_3.png"))
button_3 = Button(
    image=button_image_3,
    borderwidth=0,
    highlightthickness=0,
    command=kalkulacka,                      # DOPLNENÉ
    relief="flat",
    bg=KARTA, activebackground=KARTA, cursor="hand2"
)
button_3.place(x=665.0, y=216.0, width=295.0, height=42.0)

# ------------------------------------------------- DOPLNENÉ prvky okna ---

# Label s výsledkom kalkulačky (na ružovom podklade z Figmy)
vysledok = Label(
    window,
    text="Zadajte výnos a stlačte tlačidlo",
    bg=RUZOVA,
    fg=TMAVA_JAHODOVA,
    font=("Segoe UI", 11, "bold")
)
vysledok.place(x=670.0, y=274.0, width=285.0, height=30.0)

# Prepínač zoradeného grafu
zoradit = BooleanVar(value=False)
Checkbutton(
    window,
    text="Graf zoradený",
    variable=zoradit,
    command=prepocitaj,
    bg=KARTA,
    activebackground=KARTA,
    fg="#7C4A55",
    font=("Segoe UI", 9),
    cursor="hand2"
).place(x=528.0, y=151.0)

# Graf Matplotlib v spodnej karte
fig = Figure(figsize=(9.4, 3.9), dpi=100, facecolor=KARTA)
ax = fig.add_subplot(111)
ax.set_facecolor(KARTA)
graf = FigureCanvasTkAgg(fig, master=window)
graf.get_tk_widget().configure(bg=KARTA, highlightthickness=0)
graf.get_tk_widget().place(x=30.0, y=345.0, width=940.0, height=390.0)

prepocitaj()          # prvé vykreslenie
window.resizable(False, False)
window.mainloop()
