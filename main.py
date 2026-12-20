import tkinter as tk
from tkinter import messagebox

from arayuz.ana_pencere import AnaPencere
from hatalar import VeriTabaniHatasi
from veritabani import VeriTabani
from yonetici import SinemaYonetici


def main():
    vt = VeriTabani()
    try:
        vt.baglan()
    except VeriTabaniHatasi as hata:
        gizli_pencere = tk.Tk()
        gizli_pencere.withdraw()
        messagebox.showerror(
            "Bağlantı Hatası",
            f"{hata}\n\nMySQL servisinin açık olduğunu, veritabani.sql dosyasının "
            "çalıştırıldığını ve ayarlar.py bilgilerini kontrol edin.")
        gizli_pencere.destroy()
        return

    pencere = AnaPencere(SinemaYonetici(vt))
    pencere.mainloop()
    vt.kapat()


if __name__ == "__main__":
    main()