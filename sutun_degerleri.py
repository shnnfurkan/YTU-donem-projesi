import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path


dosya = Path(__file__).parent / "hotel_bookings.csv"

try:
    df = pd.read_csv(dosya)
except Exception as hata:
    messagebox.showerror("Dosya Hatası", str(hata))
    raise SystemExit

DEGER_SINIRI = 20

def sayi(deger):
    return f"{deger:,.0f}".replace(",", ".")

pencere = tk.Tk()
pencere.title("Hotel Booking Demand - Sütun Değerleri")
pencere.geometry("1300x750")
pencere.minsize(900, 550)

stil = ttk.Style()
stil.theme_use("clam")

stil.configure(
    "Treeview",
    rowheight=28,
    font=("Segoe UI", 10)
)

stil.configure(
    "Treeview.Heading",
    font=("Segoe UI", 10, "bold")
)

baslik = tk.Label(
    pencere,
    text="HOTEL BOOKING DEMAND - SÜTUN DEĞERLERİ",
    font=("Segoe UI", 17, "bold"),
    pady=12
)
baslik.pack()

alan = ttk.Frame(pencere)
alan.pack(
    expand=True,
    fill="both",
    padx=12,
    pady=10
)

sutunlar = (
    "No",
    "Sütun Adı",
    "Farklı Değer Sayısı",
    "Aldığı Değerler"
)

tablo = ttk.Treeview(
    alan,
    columns=sutunlar,
    show="headings"
)

genislikler = (60, 300, 160, 700)

for i, sutun in enumerate(sutunlar):
    tablo.heading(sutun, text=sutun)
    tablo.column(
        sutun,
        width=genislikler[i],
        minwidth=70,
        anchor="w"
    )

dikey = ttk.Scrollbar(
    alan,
    orient="vertical",
    command=tablo.yview
)

yatay = ttk.Scrollbar(
    alan,
    orient="horizontal",
    command=tablo.xview
)

tablo.configure(
    yscrollcommand=dikey.set,
    xscrollcommand=yatay.set
)

alan.rowconfigure(0, weight=1)
alan.columnconfigure(0, weight=1)

tablo.grid(row=0, column=0, sticky="nsew")
dikey.grid(row=0, column=1, sticky="ns")
yatay.grid(row=1, column=0, sticky="ew")


for i, sutun in enumerate(df.columns, start=1):

    degerler = df[sutun].dropna().unique()

    farkli_sayi = len(degerler)

    if farkli_sayi <= DEGER_SINIRI:

        degerler = sorted(degerler)

        deger_metni = ", ".join(
            str(deger) for deger in degerler
        )

    else:
        deger_metni = "-"

    tablo.insert(
        "",
        "end",
        values=(
            i,
            sutun,
            sayi(farkli_sayi),
            deger_metni
        )
    )

pencere.mainloop()