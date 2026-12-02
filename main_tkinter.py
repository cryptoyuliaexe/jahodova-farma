"""
Jahodová farma – grafické rozhranie (Tkinter + Matplotlib).

Okno obsahuje:
  * tlačidlo na vygenerovanie 60 náhodných výnosov záhonov,
  * štatistiku poľa (zoradenie, súčet, priemer, min, max),
  * kalkulačku tržby pre ľubovoľné číslo (Entry + Button + Label),
  * graf, v ktorom sú pôvodné hodnoty (kg) aj vypočítané hodnoty (€).
"""
import tkinter as tk
from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import logika

# Farby aplikácie (jahodová téma)
JAHODOVA = "#d62839"
ZELENA = "#2a9d4b"
POZADIE = "#fff5f5"

# Aktuálne pole výnosov – na začiatku hneď vygenerujeme dáta
vynosy = logika.generuj_vynosy()


# ---------------------------------------------------------------- funkcie ---

def aktualna_cena():
    """Načíta cenu z poľa Entry; pri chybe zobrazí hlášku a vráti None."""
    try:
        return logika.nacitaj_kladne_cislo(vstup_cena.get(), "Cena (€/kg)")
    except ValueError as chyba:
        messagebox.showerror("Chybný vstup", str(chyba))
        return None


def vypis_statistiku(cena):
    """Vypíše výsledky práce s poľom do textového poľa."""
    s = logika.statistika(vynosy)
    trzby = logika.trzba(vynosy, cena)
    riadky = [
        f"Počet záhonov:        {len(vynosy)}",
        f"Celkový výnos:        {s['spolu']} kg",
        f"Priemerný výnos:      {s['priemer']:.2f} kg",
        f"Minimum / maximum:    {s['minimum']} kg / {s['maximum']} kg",
        f"Najlepší záhon:       č. {s['najlepsi_zahon']}",
        f"Celková tržba:        {trzby.sum():.2f} € (pri {cena:.2f} €/kg)",
        "",
        "Zoradené výnosy (kg):",
        " ".join(str(x) for x in s["zoradene"]),
    ]
    vysledky.config(state="normal")
    vysledky.delete("1.0", tk.END)
    vysledky.insert(tk.END, "\n".join(riadky))
    vysledky.config(state="disabled")


def nakresli_graf(cena):
    """V jednom grafe zobrazí pôvodné hodnoty (kg) aj vypočítané (€)."""
    if zoradit.get():
        data = logika.statistika(vynosy)["zoradene"]
        os_x_popis = "Záhony (zoradené podľa výnosu)"
    else:
        data = vynosy
        os_x_popis = "Číslo záhonu"
    trzby = logika.trzba(data, cena)
    x = range(1, len(data) + 1)

    # Obe krivky sú na jednej osi Y, aby bolo vidieť, o koľko je tržba väčšia
    ax.clear()
    ax.plot(x, data, color=ZELENA, marker="o", markersize=3,
            label="Výnos (kg) – pôvodné hodnoty")
    ax.plot(x, trzby, color=JAHODOVA, marker="s", markersize=3,
            linestyle="--", label="Tržba (€) – vypočítané hodnoty")
    ax.axhline(data.mean(), color=ZELENA, linewidth=0.8, linestyle=":",
               label=f"Priemerný výnos {data.mean():.1f} kg")

    ax.set_title(f"Výnos a tržba záhonov  (Tržba = výnos × {cena:.2f} €/kg)")
    ax.set_xlabel(os_x_popis)
    ax.set_ylabel("Hodnota (kg / €)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    platno.draw()


def prepocitaj():
    """Tlačidlo 'Prepočítať' – použije novú cenu na celé pole."""
    cena = aktualna_cena()
    if cena is None:
        return
    vypis_statistiku(cena)
    nakresli_graf(cena)


def nove_data():
    """Tlačidlo 'Vygenerovať nové dáta' – nové náhodné pole výnosov."""
    global vynosy
    vynosy = logika.generuj_vynosy()
    prepocitaj()


def kalkulacka():
    """Výpočet vzorca pre ľubovoľné číslo zadané používateľom."""
    try:
        kg = logika.nacitaj_kladne_cislo(vstup_kg.get(), "Výnos (kg)")
    except ValueError as chyba:
        messagebox.showerror("Chybný vstup", str(chyba))
        return
    cena = aktualna_cena()
    if cena is None:
        return
    vysledok_kalk.config(text=f"{kg:g} kg × {cena:.2f} €/kg = {logika.trzba(kg, cena):.2f} €")


# ------------------------------------------------------------ hlavné okno ---

okno = tk.Tk()
okno.title("Jahodová farma – výnos a tržba")
okno.geometry("1000x760")
okno.configure(bg=POZADIE)

tk.Label(okno, text="Jahodová farma", font=("Arial", 20, "bold"),
         fg=JAHODOVA, bg=POZADIE).pack(pady=(10, 0))
tk.Label(okno, text="60 záhonov, náhodný výnos za sezónu 20 – 80 kg",
         font=("Arial", 10), bg=POZADIE).pack()

horny = tk.Frame(okno, bg=POZADIE)
horny.pack(fill="x", padx=15, pady=10)

# --- ľavá časť: práca s poľom
lavy = tk.LabelFrame(horny, text="Pole hodnôt", bg=POZADIE, font=("Arial", 10, "bold"))
lavy.pack(side="left", fill="both", expand=True, padx=(0, 10))

tlacidla = tk.Frame(lavy, bg=POZADIE)
tlacidla.pack(fill="x", padx=8, pady=5)
tk.Button(tlacidla, text="Vygenerovať nové dáta", bg=ZELENA, fg="white",
          command=nove_data).pack(side="left")
tk.Label(tlacidla, text="  Cena (€/kg):", bg=POZADIE).pack(side="left")
vstup_cena = tk.Entry(tlacidla, width=7)
vstup_cena.insert(0, f"{logika.CENA_ZA_KG:.2f}")
vstup_cena.pack(side="left")
tk.Button(tlacidla, text="Prepočítať", command=prepocitaj).pack(side="left", padx=5)
zoradit = tk.BooleanVar(value=False)
tk.Checkbutton(tlacidla, text="Graf zoradený", variable=zoradit, bg=POZADIE,
               command=prepocitaj).pack(side="left")

vysledky = tk.Text(lavy, height=9, width=70, font=("Consolas", 9), wrap="word")
vysledky.pack(fill="both", expand=True, padx=8, pady=(0, 8))

# --- pravá časť: kalkulačka pre ľubovoľné číslo
pravy = tk.LabelFrame(horny, text="Kalkulačka tržby", bg=POZADIE, font=("Arial", 10, "bold"))
pravy.pack(side="left", fill="y")

tk.Label(pravy, text="Výnos (kg):", bg=POZADIE).pack(anchor="w", padx=8, pady=(8, 0))
vstup_kg = tk.Entry(pravy, width=18, font=("Arial", 12))
vstup_kg.pack(padx=8)
vstup_kg.bind("<Return>", lambda e: kalkulacka())
tk.Button(pravy, text="Vypočítať tržbu", bg=JAHODOVA, fg="white",
          command=kalkulacka).pack(pady=8)
vysledok_kalk = tk.Label(pravy, text="Zadajte výnos a stlačte tlačidlo",
                         bg=POZADIE, font=("Arial", 11, "bold"), wraplength=220)
vysledok_kalk.pack(padx=8, pady=(0, 8))
tk.Label(pravy, text="Vzorec: Tržba = výnos × cena", bg=POZADIE,
         fg="gray").pack(padx=8, pady=(0, 8))

# --- graf
fig = Figure(figsize=(9.5, 4.2), dpi=100)
ax = fig.add_subplot(111)
platno = FigureCanvasTkAgg(fig, master=okno)
platno.get_tk_widget().pack(fill="both", expand=True, padx=15, pady=(0, 10))

prepocitaj()        # prvé vykreslenie
okno.mainloop()
