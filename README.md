# 20252425229_sinema_nisanur_kavusan
# Sinema Koltuk Takip Sistemi

MBP 207 Görsel Programlama – Dönem Sonu Projesi

| | |
|---|---|
| **Öğrenci** | Nisanur Kavuşan – 20252425229 |
| **Proje türü** | Bireysel (Section 1) |
| **GitHub kullanıcı adı** | nisakavusan |
| **GitHub deposu** | https://github.com/nisakavusan/20252425229_sinema_nisanur_kavusan |
| **Programlama dili** | Python 3 |
| **GUI modülü** | Tkinter (`tkinter` ve `tkinter.ttk`, Python ile birlikte gelir) |
| **Veri tabanı** | MySQL / MariaDB (XAMPP), `mysql-connector-python` kütüphanesi ile |

## Projenin amacı

Bir sinemada film, salon ve seans bilgilerini tutan ve her seans için salondaki
koltukların durumunu takip eden bir masaüstü uygulamasıdır.

Gişe görevlisi bir seans seçer; salonun planı renkli düğmeler hâlinde görünür
(yeşil: boş, kırmızı: satıldı, turuncu: rezerve). Bir koltuğa tıklayıp müşteri adını
yazarak bilet keser, bileti günceller veya iptal eder. Aynı koltuk aynı seansta ikinci
kez satılamaz. Ekranın üstünde seansın doluluk oranı gösterilir.

## Görev dağılımı

| Üye | GitHub | Yaptığı bölümler |
|---|---|---|
| Nisanur Kavuşan | nisakavusan | Tüm iş mantığı sınıfları (`modeller.py`, `yonetici.py`, `hatalar.py`), veri tabanı (`veritabani.py`, `veritabani.sql`), arayüz (`arayuz/`), dokümantasyon |

## Kurulum ve çalıştırma

1. **XAMPP**'ı kurun ve XAMPP Control Panel'den **Apache** ve **MySQL**'i başlatın.
2. MySQL satırındaki **Admin** düğmesiyle phpMyAdmin'i açın. Üstteki **SQL** sekmesine
   `veritabani.sql` dosyasının içeriğini yapıştırıp **Git**'e basın.
   Bu betik `sinema_db` veri tabanını, 4 tabloyu, örnek verileri ve uygulamanın
   bağlandığı `sinema_app` kullanıcısını oluşturur.
   (MySQL Workbench kullanılıyorsa: File → Open SQL Script → `veritabani.sql` → Execute.)
3. Projeyi PyCharm'da açın ve bir Python yorumlayıcısı (virtualenv) seçin.
4. Gerekli kütüphaneyi kurun:
   ```
   pip install -r requirements.txt
   ```
5. `main.py` dosyasını çalıştırın.

Bağlantı bilgileri `ayarlar.py` dosyasındadır. Uygulama root kullanıcısı yerine yalnızca
`sinema_db` üzerinde yetkisi olan `sinema_app` kullanıcısıyla bağlanır.

## Kullanım

| Sekme | Yapılan işlemler |
|---|---|
| **Koltuk Haritası** | Seans seçilir, salon planı çizilir. Koltuğa tıklanınca müşteri adı ve durum (SATILDI / REZERVE) girilerek **Bilet Kes**, **Güncelle**, **İptal Et** yapılır. Sağda seansın bilet listesi, üstte doluluk özeti vardır. |
| **Seanslar** | Film ve salon açılır listeden seçilir, tarih `GG.AA.YYYY SS:DD` biçiminde, fiyat TL olarak girilir. Ekle / Güncelle / Sil. |
| **Filmler** | Film adı, tür ve süre (dakika). Ekle / Güncelle / Sil. |
| **Salonlar** | Salon adı, sıra sayısı (1–26, A–Z) ve sıradaki koltuk sayısı (1–20). Kapasite otomatik hesaplanır. Ekle / Güncelle / Sil. |

Tablodan bir satır seçildiğinde form otomatik dolar. Hatalı girişlerde (boş alan, harf
içeren süre, yanlış tarih biçimi, dolu koltuğa bilet, bağlı kaydı olan filmi silme vb.)
uygulama çökmez, açıklayıcı bir hata mesajı gösterir.

## Dosya yapısı

| Dosya | Katman | İçerik |
|---|---|---|
| `main.py` | Başlangıç | Veri tabanına bağlanır, ana pencereyi açar |
| `ayarlar.py` | Ayar | MySQL bağlantı bilgileri |
| `hatalar.py` | İş mantığı | `SinemaHatasi`, `DogrulamaHatasi`, `VeriTabaniHatasi` |
| `modeller.py` | İş mantığı | `TemelKayit`, `Film`, `Salon`, `Seans`, `Bilet`, `Koltuk` |
| `yonetici.py` | İş mantığı | `SinemaYonetici`: arayüz ile veri tabanı arasındaki köprü |
| `veritabani.py` | Veri tabanı | `VeriTabani`: tüm SQL işlemleri (parametreli sorgular) |
| `arayuz/ana_pencere.py` | GUI | `AnaPencere`: dört sekmeyi toplayan pencere |
| `arayuz/ortak.py` | GUI | `CrudSekmesi`: form, tablo ve CRUD düğmelerinin ortak atası |
| `arayuz/film_sekmesi.py` | GUI | `FilmSekmesi` |
| `arayuz/salon_sekmesi.py` | GUI | `SalonSekmesi` |
| `arayuz/seans_sekmesi.py` | GUI | `SeansSekmesi` |
| `arayuz/koltuk_sekmesi.py` | GUI | `KoltukSekmesi`: renkli koltuk haritası ve bilet işlemleri |
| `veritabani.sql` | Veri tabanı | CREATE TABLE, örnek veriler (INSERT) ve temel sorgular |
| `requirements.txt` | Kurulum | `mysql-connector-python` |

## Nesne yönelimli tasarım

- **Sınıflar (GUI hariç 11):** `TemelKayit`, `Film`, `Salon`, `Seans`, `Bilet`, `Koltuk`,
  `VeriTabani`, `SinemaYonetici`, `SinemaHatasi`, `DogrulamaHatasi`, `VeriTabaniHatasi`
- **Kalıtım:** `Film`, `Salon`, `Seans` ve `Bilet` sınıfları `TemelKayit` sınıfından;
  `DogrulamaHatasi` ve `VeriTabaniHatasi` sınıfları `SinemaHatasi` sınıfından;
  `FilmSekmesi`, `SalonSekmesi` ve `SeansSekmesi` sınıfları `CrudSekmesi` sınıfından türer.
- **Kapsülleme:** Veriler `_ad` gibi korumalı alanlarda tutulur ve `@property` ile
  dışarıya açılır. Setter'lar değeri kaydetmeden önce doğrular.
- **Çok biçimlilik:** `ozet()` metodu her model sınıfında, `combo_doldur()` ve `yenile()`
  metotları sekmelerde farklı davranır.
- UML sınıf diyagramı: `sinif_diyagrami.pdf`

## Veri tabanı

| Tablo | Açıklama | İlişkiler ve kısıtlar |
|---|---|---|
| `filmler` | Film adı, tür, süre | Ad tekrar edemez (UNIQUE) |
| `salonlar` | Salon adı, sıra ve sıradaki koltuk sayısı | Ad tekrar edemez (UNIQUE) |
| `seanslar` | Film, salon, tarih-saat, fiyat | `film_id` → `filmler`, `salon_id` → `salonlar` (FOREIGN KEY); aynı salonda aynı saatte iki seans olamaz |
| `biletler` | Seans, koltuk numarası, müşteri adı, durum | `seans_id` → `seanslar` (FOREIGN KEY); aynı seansta aynı koltuk iki kez satılamaz (UNIQUE) |

Tüm sorgular `%s` yer tutucularıyla parametreli çalıştırılır (SQL injection'a karşı).

## Yapay Zekâ Kullanım Beyanı

Bu projede Anthropic'in **Claude** yapay zekâ asistanı şu amaçlarla kullanılmıştır:

- Projenin mimarisini (katmanlar, sınıflar, tablolar) planlamak
- Örnek kod ve satır satır açıklama almak
- Yazdığım kodları kontrol ettirerek hataları bulmak (örneğin getter'da `self._ad`
  yerine `self.ad` yazılması, eksik parametreler, girinti hataları)
- MySQL, PyCharm ve GitHub kurulum adımlarını öğrenmek
- Arayüz kısmında da yapay zekadan yardım alınmıstır

Kodların tamamını PyCharm'a kendim elle yazdım, her dosyayı çalıştırıp test ettim,
bulunan hataları kendim düzelttim ve her dosyayı ayrı commit'lerle GitHub'a gönderdim.
Kodun nasıl çalıştığını öğrenerek projeye ekledim.