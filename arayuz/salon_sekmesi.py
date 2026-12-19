from arayuz.ortak import CrudSekmesi


class SalonSekmesi(CrudSekmesi):
    SUTUNLAR = (("No", 50), ("Salon adı", 180), ("Sıra", 70), ("Koltuk/Sıra", 90), ("Kapasite", 80))
    ALANLAR = (
        ("ad", "Salon adı:", "entry"),
        ("satir", "Sıra Sayısı(1-26):", "entry"),
        ("sutun", "Sıradaki koltuk(1-20):", "entry"),

    )

    def kayitlari_getir(self):
        return self.yonetici.salonlari_listele()

    def satir_degerleri(self, salon):
        return salon.id, salon.ad, salon.satir_sayisi, salon.sutun_sayisi, salon.kapasite

    def form_degerleri(self, salon):
        return {"ad": salon.ad, "satir": salon.satir_sayisi, "sutun": salon.sutun_sayisi}

    def ekle(self, d):
        self.yonetici.salon_ekle(d["ad"], d["satir"], d["sutun"])

    def guncelle(self, salon_id, d):
        self.yonetici.salon_guncelle(salon_id, d["ad"], d["satir"], d["sutun"])

    def sil(self, salon_id):
        self.yonetici.salon_sil(salon_id)
