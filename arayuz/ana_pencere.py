import tkinter as tk
from tkinter import ttk

from arayuz.film_sekmesi import FilmSekmesi
from arayuz.koltuk_sekmesi import KoltukSekmesi
from arayuz.salon_sekmesi import SalonSekmesi
from arayuz.seans_sekmesi import SeansSekmesi


class AnaPencere(tk.Tk):
    def __init__(self, yonetici):
        super().__init__()
        self.title("Sinema Koltuk Takip Sistemi")
        self.geometry("1250x700")
        self.minsize(950, 600)

        ttk.Label(self, text="Sinema Koltuk Takip Sistemi",
                  font=("Segoe UI", 16, "bold")).pack(pady=(10, 0))

        self.defter = ttk.Notebook(self)
        self.defter.pack(fill="both", expand=True, padx=10, pady=10)
        self.defter.add(KoltukSekmesi(self.defter, yonetici), text="Koltuk Haritası")
        self.defter.add(SeansSekmesi(self.defter, yonetici), text="Seanslar")
        self.defter.add(FilmSekmesi(self.defter, yonetici), text="Filmler")
        self.defter.add(SalonSekmesi(self.defter, yonetici), text="Salonlar")
        self.defter.bind("<<NotebookTabChanged>>", self._sekme_degisti)

    def _sekme_degisti(self, _olay=None):
        secili_sekme = self.nametowidget(self.defter.select())
        secili_sekme.yenile()