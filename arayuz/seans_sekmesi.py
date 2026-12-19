from arayuz.ortak import CrudSekmesi


class SeansSekmesi(CrudSekmesi):
    SUTUNLAR = (("No", 50), ("Film", 210), ("Salon",120), ("Tarih/Saat", 140), ("Fiyat(TL)", 90))
    ALANLAR = (
        ("film", "Film:", "combo"),
        ("salon", "Salon:", "combo"),
        ("tarih", "Tarih:(GG.AA.YYYY SS:DD):", "entry"),
        ("fiyat", "Fiyat(TL):", "entry"),

    )

    def combo_doldur(self):
        self._girdiler["film"]["values"] = [f.ozet() for f in self.yonetici.filmleri_listele()]
        self._girdiler["salon"]["values"] = [s.ozet() for s in self.yonetici.salonlari_listele()]

    def kayitlari_getir(self):
        return self.yonetici.seanslari_listele()

    def satir_degerleri(self, seans):
        return seans.id, seans.film_adi, seans.salon_adi, seans.tarih_metni, f"{seans.fiyat:.2f}"

    def form_degerleri(self, seans):
        return {
            "film": f"{seans.film_id} - {seans.film_adi}",
            "salon": f"{seans.salon_id} - {seans.salon_adi}",
            "tarih": seans.tarih_metni,
            "fiyat": f"{seans.fiyat:.2f}",

        }

    def ekle(self, d):
        self.yonetici.seans_ekle(self.secimden_id(d["film"]), self.secimden_id(d["salon"]),
                                 d["tarih"], d["fiyat"])

    def guncelle(self, seans_id, d):
        self.yonetici.seans_guncelle(seans_id, self.secimden_id(d["film"]), self.secimden_id(d["salon"]),
                                     d["tarih"], d["fiyat"])

    def sil(self, seans_id):
        self.yonetici.seans_sil(seans_id)
