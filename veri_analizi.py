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


def sayi(deger):
    return f"{deger:,.0f}".replace(",", ".")


pencere = tk.Tk()
pencere.title("Hotel Booking Demand - Veri Analizi")
pencere.geometry("1200x750")
pencere.minsize(950, 600)

stil = ttk.Style()
stil.theme_use("clam")

stil.configure(
    "TNotebook.Tab",
    padding=(18, 10)
)

stil.configure(
    "Treeview",
    rowheight=23,
    font=("Segoe UI", 10)
)

stil.configure(
    "Treeview.Heading",
    font=("Segoe UI", 10, "bold")
)

baslik = tk.Label(
    pencere,
    text="HOTEL BOOKING DEMAND - VERİ ANALİZİ",
    font=("Segoe UI", 18, "bold"),
    pady=10
)
baslik.pack()

sekmeler = ttk.Notebook(pencere)
sekmeler.pack(
    expand=True,
    fill="both",
    padx=12,
    pady=8
)

def tablo_olustur(sayfa, basliklar, genislikler):

    alan = ttk.Frame(sayfa)
    alan.pack(
        expand=True,
        fill="both",
        padx=10,
        pady=10
    )

    tablo = ttk.Treeview(
        alan,
        columns=basliklar,
        show="headings"
    )

    for i, baslik in enumerate(basliklar):
        tablo.heading(baslik, text=baslik)

        tablo.column(
            baslik,
            width=genislikler[i],
            minwidth=80,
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

    tablo.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    dikey.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    yatay.grid(
        row=1,
        column=0,
        sticky="ew"
    )

    return tablo


def satir_ekle(tablo, *degerler):
    tablo.insert("", "end", values=degerler)


sayfa1 = ttk.Frame(sekmeler)
sekmeler.add(sayfa1, text="Genel Bilgiler")

tablo1 = tablo_olustur(
    sayfa1,
    ("Bilgi", "Değer"),
    (450, 200)
)

toplam_kayit = len(df)
toplam_eksik = int(df.isna().sum().sum())
eksik_sutun = int((df.isna().sum() > 0).sum())
tekrar = int(df.duplicated().sum())

satir_ekle(
    tablo1,
    "Toplam rezervasyon sayısı",
    sayi(toplam_kayit)
)

for otel, adet in df["hotel"].value_counts().items():
    satir_ekle(
        tablo1,
        f"{otel} rezervasyon sayısı",
        sayi(adet)
    )

satir_ekle(tablo1, "────────────────────────", "")

satir_ekle(
    tablo1,
    "Toplam eksik hücre sayısı",
    sayi(toplam_eksik)
)

satir_ekle(
    tablo1,
    "Eksik veri bulunan sütun sayısı",
    sayi(eksik_sutun)
)

satir_ekle(tablo1, "────────────────────────", "")

satir_ekle(
    tablo1,
    "Tekrarlanan satır sayısı",
    sayi(tekrar)
)

satir_ekle(tablo1, "────────────────────────", "")

iptal = df["is_canceled"].value_counts()

satir_ekle(
    tablo1,
    "İptal edilen rezervasyon",
    sayi(iptal.get(1, 0))
)

satir_ekle(
    tablo1,
    "İptal edilmeyen rezervasyon",
    sayi(iptal.get(0, 0))
)

sayfa2 = ttk.Frame(sekmeler)
sekmeler.add(sayfa2, text="Sütunlar")

tablo2 = tablo_olustur(
    sayfa2,
    (
        "No",
        "Sütun Adı",
        "Veri Tipi",
        "Dolu",
        "Eksik"
    ),
    (60, 350, 150, 150, 150)
)

for i, sutun in enumerate(df.columns, start=1):
    satir_ekle(
        tablo2,
        i,
        sutun,
        str(df[sutun].dtype),
        sayi(df[sutun].count()),
        sayi(df[sutun].isna().sum())
    )

pencere.mainloop()