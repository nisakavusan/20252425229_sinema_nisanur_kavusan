from hatalar import DogrulamaHatasi
from modeller import Bilet,Film,Koltuk,Salon,Seans


class SinemaYonetici:
    def __init__(self,veritabani):
        self._vt = veritabani


    def filmleri_listele(self):
        return [Film(s["ad"], s["tur"], s["sure_dk"], s["id"])
                for s in self._vt.filmleri_getir()]

    def film_ekle(self,ad,tur,sure_dk):
        film= Film(ad,tur,sure_dk)
        film.id = self._vt.film_ekle(film.ad,film.tur,film.sure_dk)
        return film

    def film_guncelle(self,film_id,ad,tur,sure_dk):
        film = Film(ad,tur,sure_dk,film_id)
        self._vt.film_guncelle(film.id,film.ad,film.tur,film.sure_dk)

    def film_sil(self,film_id):
        self._vt.film_sil(film_id)


    def salonlari_listele(self):
        return  [Salon(s["ad"], s["satir_sayisi"], s["sutun_sayisi"], s["id"])
                for s in self._vt.salonlari_getir()]

    def salon_ekle(self,ad,satir_sayisi,sutun_sayisi):
        salon = Salon(ad, satir_sayisi, sutun_sayisi)
        salon.id = self._vt.salon_ekle(salon.ad,salon.satir_sayisi,salon.sutun_sayisi)
        return salon

    def salon_guncelle(self,salon_id,ad,satir_sayisi,sutun_sayisi):
        salon = Salon(ad, satir_sayisi, sutun_sayisi,salon_id)
        self._vt.salon_guncelle(salon.id,salon.ad,salon.satir_sayisi,salon.sutun_sayisi)

    def salon_sil(self,salon_id):
        self._vt.salon_sil(salon_id)


    def seanslari_listele(self):
        return [Seans(s["film_id"], s["salon_id"], s["tarih_saat"], s["fiyat"],
                      s["id"], s["film_adi"], s["salon_adi"])
                for s in self._vt.seanslari_getir()]

    def seans_ekle(self,film_id,salon_id,tarih_saat,fiyat):
        seans = Seans(film_id, salon_id, tarih_saat, fiyat)
        seans.id =  self._vt.seans_ekle(seans.film_id, seans.salon_id,
                                       seans.tarih_saat, seans.fiyat)
        return seans

    def seans_guncelle (self, seans_id, film_id,salon_id,tarih_saat,fiyat):
        seans = Seans(film_id, salon_id, tarih_saat, fiyat,seans_id)
        self._vt.seans_guncelle(seans.id,seans.film_id,seans.salon_id,seans.tarih_saat,seans.fiyat)

    def seans_sil(self, seans_id):
        self._vt.seans_sil(seans_id)

    def biletleri_listele(self, seans_id):
        return [Bilet(b["seans_id"], b["koltuk_no"], b["musteri_adi"], b["durum"], b["id"])
                for b in self._vt.biletleri_getir(seans_id)]

    def koltuk_haritasi(self, seans_id):
        satir = self._vt.seans_salonu_getir(seans_id)
        if satir is None:
            raise DogrulamaHatasi("Seans bulunamadı.")
        salon = Salon(satir["ad"], satir["satir_sayisi"], satir["sutun_sayisi"], satir["id"])
        biletler = {bilet.koltuk_no: bilet for bilet in self.biletleri_listele(seans_id)}
        return [[Koltuk(kod, biletler.get(kod)) for kod in sira]
                for sira in salon.koltuk_kodlari()]

    def bilet_kes(self,seans_id,koltuk_no,musteri_adi,durum):
        bilet = Bilet(seans_id, koltuk_no, musteri_adi, durum)
        bilet.id = self._vt.bilet_ekle(bilet.seans_id,bilet.koltuk_no,bilet.musteri_adi,bilet.durum)

        return bilet

    def bilet_guncelle(self,bilet,musteri_adi,durum):
        yeni = Bilet(bilet.seans_id,bilet.koltuk_no,musteri_adi,durum,bilet.id)
        self._vt.bilet_guncelle(yeni.id,yeni.musteri_adi,yeni.durum)

    def bilet_iptal(self,bilet_id):
        self._vt.bilet_sil(bilet_id)

    @staticmethod
    def doluluk_ozeti(koltuklar):
        sayac = {Koltuk.BOS: 0, Bilet.SATILDI: 0, Bilet.REZERVE: 0}
        for koltuk in koltuklar:
            sayac[koltuk.durum] +=1
        toplam = sum(sayac.values())
        dolu = sayac[Bilet.SATILDI] + sayac[Bilet.REZERVE]
        oran = dolu * 100 / toplam if toplam else 0
        return sayac,oran





