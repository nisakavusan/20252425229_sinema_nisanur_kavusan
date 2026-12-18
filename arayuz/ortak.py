import tkinter as tk
from tkinter import messagebox, ttk

from hatalar import DogrulamaHatasi, SinemaHatasi


class CrudSekmesi(ttk.Frame):
    SUTUNLAR = ()
    ALANLAR = ()

    def __init__(self, ana, yonetici):
        super().__init__(ana, padding=10)
        self.yonetici = yonetici
        self._kayitlar = {}
        self._secili_id = None
        self._girdiler = {}
        self._form_olustur()
        self._tablo_olustur()
        self.yenile()

    def _form_olustur(self):
        form = ttk.LabelFrame(self, text="Kayıt Bilgileri", padding=10)
        form.pack(side="left", fill="y", padx=(0, 10))
        for satir, (anahtar, etiket, tip) in enumerate(self.ALANLAR):
            ttk.Label(form, text=etiket).grid(row=satir, column=0, sticky="w", pady=4)
            if tip == "combo":
                girdi = ttk.Combobox(form, state="readonly", width=28)
            else:
                girdi = ttk.Entry(form, width=30)
            girdi.grid(row=satir, column=1, pady=4)
            self._girdiler[anahtar] = girdi

        dugmeler = ttk.Frame(form)
        dugmeler.grid(row=len(self.ALANLAR), column=0, columnspan=2, pady=12)
        ttk.Button(dugmeler, text="Ekle", command=self._ekle_tikla).pack(side="left", padx=2)
        ttk.Button(dugmeler, text="Güncelle", command=self._guncelle_tikla).pack(side="left", padx=2)
        ttk.Button(dugmeler, text="Sil", command=self._sil_tikla).pack(side="left", padx=2)
        ttk.Button(dugmeler, text="Temizle", command=self.formu_temizle).pack(side="left", padx=2)

    def _tablo_olustur(self):
        cerceve = ttk.Frame(self)
        cerceve.pack(side="left", fill="both", expand=True)
        kimlikler = [f"s{i}" for i in range(len(self.SUTUNLAR))]
        self.tablo = ttk.Treeview(cerceve, columns=kimlikler, show="headings", selectmode="browse")
        for kimlik, (baslik, genislik) in zip(kimlikler, self.SUTUNLAR):
            self.tablo.heading(kimlik, text=baslik)
            self.tablo.column(kimlik, width=genislik, anchor="w")
        kaydirma = ttk.Scrollbar(cerceve, orient="vertical", command=self.tablo.yview)
        self.tablo.configure(yscrollcommand=kaydirma.set)
        self.tablo.pack(side="left", fill="both", expand=True)
        kaydirma.pack(side="right", fill="y")
        self.tablo.bind("<<TreeviewSelect>>", self._satir_secildi)

    def yenile(self):
        self.tablo.delete(*self.tablo.get_children())
        self._kayitlar.clear()
        try:
            for kayit in self.kayitlari_getir():
                satir = self.tablo.insert("", "end", values=self.satir_degerleri(kayit))
                self._kayitlar[satir] = kayit
            self.combo_doldur()
        except SinemaHatasi as hata:
            messagebox.showerror("Hata", str(hata))
        self.formu_temizle()

    def formu_temizle(self):
        self._secili_id = None
        for girdi in self._girdiler.values():
            if isinstance(girdi, ttk.Combobox):
                girdi.set("")
            else:
                girdi.delete(0, tk.END)
        self.tablo.selection_remove(self.tablo.selection())

    def _satir_secildi(self, _olay=None):
        secim = self.tablo.selection()
        if not secim:
            return
        kayit = self._kayitlar[secim[0]]
        self._secili_id = kayit.id
        for anahtar, deger in self.form_degerleri(kayit).items():
            girdi = self._girdiler[anahtar]
            if isinstance(girdi, ttk.Combobox):
                girdi.set(deger)
            else:
                girdi.delete(0, tk.END)
                girdi.insert(0, str(deger))

    def _formu_oku(self):
        return {anahtar: girdi.get().strip() for anahtar, girdi in self._girdiler.items()}

    def _islem_yap(self, islem, basari_mesaji):
        try:
            islem()
        except SinemaHatasi as hata:
            messagebox.showerror("Hata", str(hata))
            return
        except Exception as hata:
            messagebox.showerror("Beklenmeyen Hata", str(hata))
            return
        messagebox.showinfo("Bilgi", basari_mesaji)
        self.yenile()

    def _ekle_tikla(self):
        self._islem_yap(lambda: self.ekle(self._formu_oku()), "Kayit eklendi.")

    def _guncelle_tikla(self):
        if self._secili_id is None:
            messagebox.showwarning("Uyarı", "Önce tablodan bir kayıt seçin.")
            return
        secili = self._secili_id
        self._islem_yap(lambda: self.guncelle(secili, self._formu_oku()), "Kayıt güncellendi.")

    def _sil_tikla(self):
        if self._secili_id is None:
            messagebox.showwarning("Uyarı", "Önce tablodan bir kayıt seçin.")
            return
        if not messagebox.askyesno("Onay", "Seçili kayıt silinsin mi?"):
            return
        secili = self._secili_id
        self._islem_yap(lambda: self.sil(secili), "Kayit silindi.")

    @staticmethod
    def secimden_id(metin):
        if not metin:
            raise DogrulamaHatasi("Lütfen listeden bir seçim yapın.")
        return int(metin.split("-")[0])

    def combo_doldur(self):
        pass

    def kayitlari_getir(self):
        raise NotImplementedError

    def satir_degerleri(self, kayit):
        raise NotImplementedError

    def form_degerleri(self, kayit):
        raise NotImplementedError

    def ekle(self, degerler):
        raise NotImplementedError

    def guncelle(self, kayit_id, degerler):
        raise NotImplementedError

    def sil(self, kayit_id):
        raise NotImplementedError
