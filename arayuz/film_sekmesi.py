from arayuz.ortak import CrudSekmesi


class FilmSekmesi(CrudSekmesi):
    SUTUNLAR = (("No", 50), ("Film adı", 240), ("Tür", 130), ("Süre(dk)", 80))
    ALANLAR = (
        ("ad", "Film adı:", "entry"),
        ("tur", "Tür:", "entry"),
        ("sure", "Süre(dk):", "entry"),
    )

    def kayitlari_getir(self):
        return self.yonetici.filmleri_listele()

    def satir_degerleri(self, film):
        return film.id, film.ad, film.tur, film.sure_dk

    def form_degerleri(self, film):
        return {"ad": film.ad, "tur": film.tur, "sure": film.sure_dk}

    def ekle(self, d):
        self.yonetici.film_ekle(d["ad"], d["tur"], d["sure"])

    def guncelle(self, film_id, d):
        self.yonetici.film_guncelle(film_id, d["ad"], d["tur"], d["sure"])

    def sil(self, film_id):
        self.yonetici.film_sil(film_id)
