import tkinter as tk
from tkinter import messagebox, ttk

from hatalar import SinemaHatasi
from modeller import Bilet


class KoltukSekmesi(ttk.Frame):
    def __init__(self, ana, yonetici):
        super().__init__(ana, padding=10)
        self.yonetici = yonetici
        self._seans_metinleri = {}
        self._seans_id = None
        self._koltuklar = {}
        self._dugmeler = {}
        self._secili_kod = None
        self._ust_bolum_olustur()
        self._alt_bolum_olustur()
        self.yenile()

    def _ust_bolum_olustur(self):
        ust = ttk.Frame(self)
        ust.pack(fill="x", pady=(0, 10))
        ttk.Label(ust, text="Seans:").pack(side="left")
        self.seans_kutusu = ttk.Combobox(ust, state="readonly", width=55)
        self.seans_kutusu.pack(side="left", padx=5)
        self.seans_kutusu.bind("<<ComboboxSelected>>", lambda _olay: self.haritayi_ciz())
        self.ozet_etiketi = ttk.Label(ust, text="")
        self.ozet_etiketi.pack(side="left", padx=15)

    def _alt_bolum_olustur(self):
        alt = ttk.Frame(self)
        alt.pack(fill="both", expand=True)

        sag = ttk.Frame(alt)
        sag.pack(side="right", fill="y", padx=(10, 0))

        self.harita = ttk.LabelFrame(alt, text="Salon Planı", padding=10)
        self.harita.pack(side="left", fill="both", expand=True)

        form = ttk.LabelFrame(sag, text="Bilet İşlemleri", padding=10)
        form.pack(fill="x")
        ttk.Label(form, text="Koltuk:").grid(row=0, column=0, sticky="w", pady=3)
        self.koltuk_etiketi = ttk.Label(form, text="-", font=("Segoe UI", 10, "bold"))
        self.koltuk_etiketi.grid(row=0, column=1, sticky="w")
        ttk.Label(form, text="Müşteri adı:").grid(row=1, column=0, sticky="w", pady=3)
        self.musteri_girdisi = ttk.Entry(form, width=22)
        self.musteri_girdisi.grid(row=1, column=1, pady=3)
        ttk.Label(form, text="Durum:").grid(row=2, column=0, sticky="w", pady=3)
        self.durum_kutusu = ttk.Combobox(form, state="readonly", width=19, values=Bilet.DURUMLAR)
        self.durum_kutusu.grid(row=2, column=1, pady=3)
        self.durum_kutusu.set(Bilet.SATILDI)

        dugmeler = ttk.Frame(form)
        dugmeler.grid(row=3, column=0, columnspan=2, pady=10)
        ttk.Button(dugmeler, text="Bilet Kes", command=self._bilet_kes).pack(side="left", padx=2)
        ttk.Button(dugmeler, text="Güncelle", command=self._bilet_guncelle).pack(side="left", padx=2)
        ttk.Button(dugmeler, text="İptal Et", command=self._bilet_iptal).pack(side="left", padx=2)

        lejant = ttk.Frame(sag)
        lejant.pack(fill="x", pady=8)
        for metin, renk in (("Boş", "#2e7d32"), ("Satıldı", "#c62828"), ("Rezerve", "#ef6c00")):
            tk.Label(lejant, text=metin, bg=renk, fg="white", width=8).pack(side="left", padx=2)

        ttk.Label(sag, text="Bu seansın biletleri:").pack(anchor="w")
        self.bilet_tablosu = ttk.Treeview(sag, columns=("k", "m", "d"), show="headings", height=12)
        for kimlik, baslik, genislik in (("k", "Koltuk", 55), ("m", "Müşteri", 130), ("d", "Durum", 75)):
            self.bilet_tablosu.heading(kimlik, text=baslik)
            self.bilet_tablosu.column(kimlik, width=genislik)
        self.bilet_tablosu.pack(fill="both", expand=True)
        self.bilet_tablosu.bind("<<TreeviewSelect>>", self._tablodan_sec)

    def yenile(self):
        try:
            seanslar = self.yonetici.seanslari_listele()
        except SinemaHatasi as hata:
            messagebox.showerror("Hata", str(hata))
            return
        self._seans_metinleri = {seans.ozet(): seans.id for seans in seanslar}
        self.seans_kutusu["values"] = list(self._seans_metinleri)
        if self.seans_kutusu.get() not in self._seans_metinleri:
            self.seans_kutusu.set("")
        self.haritayi_ciz()

    def haritayi_ciz(self):
        for eleman in self.harita.winfo_children():
            eleman.destroy()
        self._koltuklar = {}
        self._dugmeler = {}
        self._secili_kod = None
        self._formu_temizle()

        self._seans_id = self._seans_metinleri.get(self.seans_kutusu.get())
        if self._seans_id is None:
            ttk.Label(self.harita, text="Koltukları görmek için bir seans seçin.").grid()
            self.ozet_etiketi.config(text="")
            self._bilet_tablosunu_doldur()
            return

        try:
            siralar = self.yonetici.koltuk_haritasi(self._seans_id)
        except SinemaHatasi as hata:
            messagebox.showerror("Hata", str(hata))
            return

        sutun_sayisi = len(siralar[0])
        ttk.Label(self.harita, text="━━━━━━━━━━  PERDE  ━━━━━━━━━━").grid(
            row=0, column=0, columnspan=sutun_sayisi + 1, pady=(0, 12))
        for satir_no, sira in enumerate(siralar, start=1):
            ttk.Label(self.harita, text=sira[0].kod[0], width=2).grid(row=satir_no, column=0)
            for sutun_no, koltuk in enumerate(sira, start=1):
                self._koltuklar[koltuk.kod] = koltuk
                dugme = tk.Button(self.harita, text=koltuk.kod, width=4, bg=koltuk.renk, fg="white",
                                  font=("Segoe UI", 8), padx=0, pady=0,
                                  activebackground=koltuk.renk, activeforeground="white",
                                  command=lambda kod=koltuk.kod: self._koltuk_sec(kod))
                dugme.grid(row=satir_no, column=sutun_no, padx=1, pady=1)
                self._dugmeler[koltuk.kod] = dugme

        sayac, oran = self.yonetici.doluluk_ozeti(self._koltuklar.values())
        self.ozet_etiketi.config(
            text=f"Boş: {sayac['BOS']}   Satılan: {sayac['SATILDI']}   "
                 f"Rezerve: {sayac['REZERVE']}   Doluluk: %{oran:.0f}")
        self._bilet_tablosunu_doldur()

    def _bilet_tablosunu_doldur(self):
        self.bilet_tablosu.delete(*self.bilet_tablosu.get_children())
        for kod, koltuk in self._koltuklar.items():
            if koltuk.bilet is not None:
                self.bilet_tablosu.insert("", "end", iid=kod,
                                          values=(kod, koltuk.bilet.musteri_adi, koltuk.bilet.durum))

    def _koltuk_sec(self, kod):
        if self._secili_kod in self._dugmeler:
            self._dugmeler[self._secili_kod].config(relief="raised", bd=2)
        self._secili_kod = kod
        self._dugmeler[kod].config(relief="sunken", bd=4)
        koltuk = self._koltuklar[kod]
        self.koltuk_etiketi.config(text=kod)
        self.musteri_girdisi.delete(0, tk.END)
        if koltuk.bilet is not None:
            self.musteri_girdisi.insert(0, koltuk.bilet.musteri_adi)
            self.durum_kutusu.set(koltuk.bilet.durum)
        else:
            self.durum_kutusu.set(Bilet.SATILDI)

    def _tablodan_sec(self, _olay=None):
        secim = self.bilet_tablosu.selection()
        if secim and secim[0] != self._secili_kod:
            self._koltuk_sec(secim[0])

    def _formu_temizle(self):
        self.koltuk_etiketi.config(text="-")
        self.musteri_girdisi.delete(0, tk.END)
        self.durum_kutusu.set(Bilet.SATILDI)

    def _secili_koltuk(self):
        if self._secili_kod is None:
            messagebox.showwarning("Uyarı", "Önce haritadan bir koltuk seçin.")
            return None
        return self._koltuklar[self._secili_kod]

    def _islem_yap(self, islem, basari_mesaji):
        try:
            islem()
        except SinemaHatasi as hata:
            messagebox.showerror("Hata", str(hata))
            return
        except Exception as hata:
            messagebox.showerror("Beklenmeyen hata", str(hata))
            return
        messagebox.showinfo("Bilgi", basari_mesaji)
        secili = self._secili_kod
        self.haritayi_ciz()
        if secili in self._dugmeler:
            self._koltuk_sec(secili)

    def _bilet_kes(self):
        koltuk = self._secili_koltuk()
        if koltuk is None:
            return
        if not koltuk.bos_mu:
            messagebox.showwarning("Uyarı", "Bu koltuk dolu. Güncelle veya İptal Et kullanın.")
            return
        self._islem_yap(
            lambda: self.yonetici.bilet_kes(self._seans_id, koltuk.kod,
                                            self.musteri_girdisi.get(), self.durum_kutusu.get()),
            f"{koltuk.kod} koltuğu için bilet kesildi.")

    def _bilet_guncelle(self):
        koltuk = self._secili_koltuk()
        if koltuk is None:
            return
        if koltuk.bos_mu:
            messagebox.showwarning("Uyarı", "Bu koltuk boş. Önce Bilet Kes kullanın.")
            return
        self._islem_yap(
            lambda: self.yonetici.bilet_guncelle(koltuk.bilet, self.musteri_girdisi.get(),
                                                 self.durum_kutusu.get()),
            f"{koltuk.kod} koltuğunun bileti güncellendi.")

    def _bilet_iptal(self):
        koltuk = self._secili_koltuk()
        if koltuk is None:
            return
        if koltuk.bos_mu:
            messagebox.showwarning("Uyarı", "Bu koltuk zaten boş.")
            return
        if not messagebox.askyesno("Onay", f"{koltuk.kod} koltuğunun bileti iptal edilsin mi?"):
            return
        self._islem_yap(lambda: self.yonetici.bilet_iptal(koltuk.bilet.id),
                        f"{koltuk.kod} koltuğu boşaltıldı.")
