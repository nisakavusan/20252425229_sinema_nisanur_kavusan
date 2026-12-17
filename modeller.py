import re
from datetime import datetime

from hatalar import DogrulamaHatasi


class TemelKayit:

    def __init__(self, kayit_id=None):
        self.id = kayit_id

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, deger):
        if deger is not None and (not isinstance(deger, int) or deger <= 0):
            raise DogrulamaHatasi("Kayıt numarası pozitif bir tam sayı olmalı")
        self._id = deger

    def ozet(self):
        return str(self.id)

    @staticmethod
    def _metin_dogrula(deger,alan_adi,en_fazla):
        deger = str(deger).strip()
        if not deger:
            raise DogrulamaHatasi(f"{alan_adi}: boş bırakılamaz")
        if len(deger) > en_fazla:
            raise DogrulamaHatasi(f"{alan_adi} en fazla {en_fazla} karakter olabilir")
        return deger

    @staticmethod
    def _tamsayi_dogrula(deger,alan_adi,en_az,en_cok):
        try:
            sayi = int(str(deger).strip())
        except ValueError:
            raise DogrulamaHatasi(f"{alan_adi} bir tam sayı olmalı.")
        if not en_az <= sayi <= en_cok:
            raise DogrulamaHatasi(f"{alan_adi} {en_az} ile {en_cok} arasında olmalı.")
        return sayi

class Film(TemelKayit):
    def __init__(self, ad, tur, sure_dk , kayit= None):
        super().__init__(kayit)
        self.ad = ad
        self.tur = tur
        self.sure_dk = sure_dk

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        self._ad = self._metin_dogrula(deger, "Film adı", 100)

    @property
    def tur(self):
        return self._tur

    @tur.setter
    def tur(self, deger):
        self._tur = self._metin_dogrula(deger, "Tür",50)

    @property
    def sure_dk(self):
        return self._sure_dk

    @sure_dk.setter
    def sure_dk(self, deger):
        self._sure_dk = self._tamsayi_dogrula(deger, "Süre", 1,400)

    def ozet(self):
        return f"{self.id} - {self.ad}"


class Salon(TemelKayit):
    def __init__(self, ad, satir_sayisi, sutun_sayisi, kayit_id= None):
        super().__init__(kayit_id)
        self.ad = ad
        self.satir_sayisi = satir_sayisi
        self.sutun_sayisi = sutun_sayisi

    @property
    def ad (self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        self._ad = self._metin_dogrula(deger,"Salon adı", 50)

    @property
    def satir_sayisi (self):
        return self._satir_sayisi

    @satir_sayisi.setter
    def satir_sayisi(self, deger):
        self._satir_sayisi = self._tamsayi_dogrula(deger, "Sıra Sayısı",1,26)

    @property
    def sutun_sayisi (self):
        return self._sutun_sayisi

    @sutun_sayisi.setter
    def sutun_sayisi(self, deger):
        self._sutun_sayisi = self._tamsayi_dogrula(deger, "Sıradaki koltuk sayısı",1,20)

    @property
    def kapasite(self):
        return self.satir_sayisi * self.sutun_sayisi

    def koltuk_kodlari(self):
        return[
            [f"{chr(65+ sira)}{numara}" for numara in range(1,self.sutun_sayisi+1)]
            for sira in range(self.satir_sayisi)]


    def ozet(self):
        return f"{self.id} - {self.ad} "

class Seans(TemelKayit):
    TARIH_BICIMI = "%d.%m.%Y %H:%M"

    def __init__(self, film_id, salon_id, tarih_saat, fiyat,
                 kayit_id=None, film_adi="", salon_adi=""):


        super().__init__(kayit_id)
        self.film_id = self._tamsayi_dogrula(film_id,"Film",1,10**9)
        self.salon_id =self._tamsayi_dogrula(salon_id,"Salon",1,10**9)
        self.tarih_saat = tarih_saat
        self.fiyat = fiyat
        self.film_adi = film_adi
        self.salon_adi = salon_adi


    @property
    def tarih_saat(self):
        return self._tarih_saat

    @tarih_saat.setter
    def tarih_saat(self, deger):
        if isinstance(deger, datetime):
            self._tarih_saat = deger
            return
        try:
            self._tarih_saat = datetime.strptime(str(deger).strip(), self.TARIH_BICIMI)
        except ValueError:
            raise DogrulamaHatasi("Tarih GG.AA.YYYY SS:DD biçiminde olmalı. Örn: 20.12.2026 20:30")

    @property
    def tarih_metni(self):
        return self._tarih_saat.strftime(self.TARIH_BICIMI)

    @property
    def fiyat(self):
        return self._fiyat

    @fiyat.setter
    def fiyat(self, deger):
        try:
            fiyat = float(str(deger).strip().replace(",","."))
        except ValueError:
            raise DogrulamaHatasi("Fiyat sayı olmalı.")
        if not 0 < fiyat <= 10000:
            raise DogrulamaHatasi("Fiyat 0'dan büyük ve 10000'den küçük olmalı.")
        self._fiyat = round(fiyat, 2)


    def ozet(self):
        return f"{self.id} - {self.film_adi} | {self.salon_adi} | {self.tarih_metni}"


class Bilet(TemelKayit):
    SATILDI = "SATILDI"
    REZERVE = "REZERVE"
    DURUMLAR = (SATILDI, REZERVE)
    KOLTUK_DESENI = re.compile(r"^[A-Z]([1-9]|1[0-9]|20)$")

    def __init__(self, seans_id,koltuk_no,musteri_adi,durum=SATILDI, kayit_id=None):
        super().__init__(kayit_id)
        self.seans_id = self._tamsayi_dogrula(seans_id,"Seans",1, 10**9)
        self.koltuk_no = koltuk_no
        self.musteri_adi = musteri_adi
        self.durum = durum

    @property
    def koltuk_no(self):
        return self._koltuk_no

    @koltuk_no.setter
    def koltuk_no(self, deger):
        deger = str(deger).upper()
        if not self.KOLTUK_DESENI.match(deger):
            raise DogrulamaHatasi ("Koltuk numarası harf ve sayıdan oluşmalı.")
        self._koltuk_no = deger

    @property
    def musteri_adi(self):
        return self._musteri_adi

    @musteri_adi.setter
    def musteri_adi(self, deger):
        deger = self._metin_dogrula(deger,"Musteri Adi",100)

        if len(deger) < 2:
            raise DogrulamaHatasi("Müşteri adı en az 2 karakter olmalı.")
        self._musteri_adi = deger

    @property
    def durum(self):
        return self._durum


    @durum.setter
    def durum(self, deger):
        if deger not in self.DURUMLAR:
            raise DogrulamaHatasi("Durum SATILDI veya REZERVE olmalı.")
        self._durum = deger

    def ozet(self):
        return f"{self.koltuk_no} - {self.musteri_adi}"

class Koltuk:

    BOS = "BOS"
    RENKLER = {BOS: "#2e7d32", Bilet.SATILDI: "#c62828", Bilet.REZERVE: "#ef6c00"}

    def __init__(self,kod, bilet=None):
        self._kod = kod
        self._bilet = bilet

    @property
    def kod(self):
        return self._kod

    @property
    def bilet(self):
        return self._bilet

    @property
    def durum(self):
        return self._bilet.durum if self._bilet else self.BOS

    @property
    def bos_mu (self):
        return self._bilet is None

    @property
    def renk(self):
        return self.RENKLER[self.durum]






