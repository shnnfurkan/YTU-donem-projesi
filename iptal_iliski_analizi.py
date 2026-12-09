import pandas as pd
import numpy as np
import tkinter as tk
from tkinter import ttk
from scipy.stats import chi2_contingency

df = pd.read_csv("hotel_bookings.csv")

hedef = "is_canceled"
cikarilan = ["reservation_status", "reservation_status_date"]

kategorik_kodlar = ["agent", "company"]

def cramers_v(sutun):
    gruplar = df[sutun].astype("string").fillna("Eksik")
    capraz = pd.crosstab(gruplar, df[hedef])

    if min(capraz.shape) < 2:
        return np.nan

    chi2 = chi2_contingency(capraz, correction=False)[0]
    n = capraz.to_numpy().sum()

    return np.sqrt(
        (chi2 / n) /
        min(capraz.shape[0] - 1, capraz.shape[1] - 1)
    )

sayisallar = []
kategorikler = []
digerleri = []

for sutun in df.columns:
    if sutun == hedef:
        digerleri.append((sutun, "Hedef"))

    elif sutun in cikarilan:
        digerleri.append((sutun, "Çıkarıldı"))

    elif (
        pd.api.types.is_numeric_dtype(df[sutun])
        and sutun not in kategorik_kodlar
    ):
        r = df[sutun].corr(df[hedef])
        sonuc = f"{r:+.3f}" if pd.notna(r) else "Hesaplanamadı"
        sayisallar.append((sutun, sonuc))

    else:
        v = cramers_v(sutun)
        sonuc = f"{v:.3f}" if pd.notna(v) else "Hesaplanamadı"
        kategorikler.append((sutun, sonuc))

pencere = tk.Tk()
pencere.title("Sütunların İptal ile Korelasyonu")
pencere.geometry("720x800")

cerceve = ttk.Frame(pencere, padding=10)
cerceve.pack(fill="both", expand=True)

tablo = ttk.Treeview(
    cerceve,
    columns=("sutun", "deger"),
    show="tree headings"
)

tablo.heading("#0", text="Bölüm")
tablo.heading("sutun", text="Sütun Adı")
tablo.heading("deger", text="Korelasyon / İlişki")

tablo.column("#0", width=140)
tablo.column("sutun", width=330)
tablo.column("deger", width=170, anchor="center")

sayisal_grup = tablo.insert(
    "", "end", text="1. SAYISAL (Pearson)", open=True
)

kategorik_grup = tablo.insert(
    "", "end", text="2. KATEGORİK (Cramér's V)", open=True
)

diger_grup = tablo.insert(
    "", "end", text="3. HEDEF / ÇIKARILAN", open=True
)

for sutun, deger in sayisallar:
    tablo.insert(sayisal_grup, "end", values=(sutun, deger))

for sutun, deger in kategorikler:
    tablo.insert(kategorik_grup, "end", values=(sutun, deger))

for sutun, deger in digerleri:
    tablo.insert(diger_grup, "end", values=(sutun, deger))

kaydirma = ttk.Scrollbar(
    cerceve,
    orient="vertical",
    command=tablo.yview
)

tablo.configure(yscrollcommand=kaydirma.set)

tablo.pack(side="left", fill="both", expand=True)
kaydirma.pack(side="right", fill="y")

ttk.Label(
    pencere,
    text="Pearson: -1 ile +1   |   Cramér's V: 0 ile 1"
).pack(pady=8)

pencere.mainloop()