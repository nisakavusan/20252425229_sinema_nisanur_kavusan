import mysql.connector
from mysql.connector import Error

from ayarlar import DB_AYARLARI
from hatalar import VeriTabaniHatasi

class VeriTabani:
    def __init__(self, ayarlar = None):
        self._ayarlar = ayarlar or DB_AYARLARI
        self._baglanti = None


    def baglan(self):
        try:
            self._baglanti = mysql.connector.connect(**self._ayarlar)
        except Error as hata:
            raise VeriTabaniHatasi(f"MYSQL'e bağlanılmadı: {hata}")

    def kapat(self):
        if self._baglanti is not None and self._baglanti.is_connected():
            self._baglanti.close()

    def _calistir(self, sorgu, parametreler=(), sonuc_getir=False):

        if self._baglanti is None or not self._baglanti.is_connected():
            self.baglan()

        imlec= self._baglanti.cursor(dictionary=True)

        try:
            imlec.execute(sorgu,parametreler)
            sonuc = imlec.fetchall() if sonuc_getir else imlec.lastrowid
            self._baglanti.commit()
            return sonuc
        except Error as hata:
            self._baglanti.rollback()
            raise VeriTabaniHatasi(self._hata_mesaji(hata))
        finally:
            imlec.close()

    @staticmethod
    def _hata_mesaji(hata):
        if hata.errno == 1062:
            return "Bu kayıt zaten var"

        if hata.errno == 1451:
            return "Bu kayda bağlı başka kayıtlar var. Onları silin."

        if hata.errno == 1452:
            return  "Seçilen ilişkili kayıt bulunmadı."

        return f"Veritabanı hatası: {hata.msg}"


    def filmleri_getir(self):
        return self._calistir("SELECT id, ad, tur, sure_dk FROM filmler ORDER BY ad",
                              sonuc_getir=True)

    def film_ekle(self,ad,tur,sure_dk):
        return self._calistir("INSERT INTO filmler (ad, tur, sure_dk) VALUES (%s, %s, %s)",
                              (ad, tur, sure_dk))

    def film_guncelle(self, film_id,ad,tur,sure_dk):
        self._calistir("UPDATE filmler SET ad = %s, tur = %s, sure_dk = %s WHERE id = %s",
                       (ad, tur, sure_dk, film_id))


    def film_sil(self,film_id):
        self._calistir("DELETE FROM filmler WHERE id = %s", (film_id,))


    def salonlari_getir(self):
        return self._calistir("SELECT id, ad, satir_sayisi, sutun_sayisi FROM salonlar ORDER BY ad",
            sonuc_getir=True)

    def salon_ekle(self,ad,satir_sayisi,sutun_sayisi):
        return self._calistir("INSERT INTO salonlar (ad, satir_sayisi, sutun_sayisi) VALUES (%s, %s, %s)",
            (ad, satir_sayisi, sutun_sayisi))

    def salon_guncelle(self, salon_id, ad, satir_sayisi,sutun_sayisi):
        self._calistir( "UPDATE salonlar SET ad = %s, satir_sayisi = %s, sutun_sayisi = %s WHERE id = %s",
            (ad, satir_sayisi, sutun_sayisi, salon_id))

    def salon_sil(self,salon_id):
        self._calistir("DELETE FROM salonlar WHERE id = %s", (salon_id,))


    def seanslari_getir(self):
        return self._calistir("""SELECT se.id, se.film_id, se.salon_id, se.tarih_saat, se.fiyat,
                      f.ad AS film_adi, sa.ad AS salon_adi
               FROM seanslar se
               JOIN filmler f   ON f.id = se.film_id
               JOIN salonlar sa ON sa.id = se.salon_id
               ORDER BY se.tarih_saat""",
            sonuc_getir=True)

    def seans_ekle(self,film_id,salon_id,tarih_saat,fiyat):
        return self._calistir( "INSERT INTO seanslar (film_id, salon_id, tarih_saat, fiyat) VALUES (%s, %s, %s, %s)",
            (film_id, salon_id, tarih_saat, fiyat))

    def seans_guncelle(self,seans_id,film_id,salon_id,tarih_saat,fiyat):
        self._calistir( """UPDATE seanslar SET film_id = %s, salon_id = %s, tarih_saat = %s, fiyat = %s
               WHERE id = %s""",
            (film_id, salon_id, tarih_saat, fiyat, seans_id))

    def seans_sil(self,seans_id):
        self._calistir("DELETE FROM seanslar WHERE id = %s", (seans_id,))

    def seans_salonu_getir(self, seans_id):
        satirlar = self._calistir(
            """SELECT sa.id, sa.ad, sa.satir_sayisi, sa.sutun_sayisi
               FROM seanslar se JOIN salonlar sa ON sa.id = se.salon_id
               WHERE se.id = %s""",
            (seans_id,), sonuc_getir=True)
        return satirlar[0] if satirlar else None


    def biletleri_getir(self, seans_id):
        return self._calistir(  """SELECT id, seans_id, koltuk_no, musteri_adi, durum
               FROM biletler WHERE seans_id = %s ORDER BY koltuk_no""",
            (seans_id,), sonuc_getir=True)


    def bilet_ekle(self,seans_id,koltuk_no,musteri_adi,durum):
        return self._calistir("""INSERT INTO biletler (seans_id, koltuk_no, musteri_adi, durum)
               VALUES (%s, %s, %s, %s)""",
            (seans_id, koltuk_no, musteri_adi, durum))

    def bilet_guncelle(self,bilet_id,musteri_adi,durum):
        self._calistir("UPDATE biletler SET musteri_adi = %s, durum = %s WHERE id = %s",
                       (musteri_adi, durum, bilet_id))

    def bilet_sil(self,bilet_id):
        self._calistir("DELETE FROM biletler WHERE id = %s", (bilet_id,))




