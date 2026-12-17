
SET NAMES utf8mb4;
DROP DATABASE IF EXISTS sinema_db;
CREATE DATABASE sinema_db CHARACTER SET utf8mb4 COLLATE utf8mb4_turkish_ci;
USE sinema_db;


CREATE USER IF NOT EXISTS 'sinema_app'@'localhost' IDENTIFIED BY 'Sinema2026!';
GRANT SELECT, INSERT, UPDATE, DELETE ON sinema_db.* TO 'sinema_app'@'localhost';
FLUSH PRIVILEGES;


CREATE TABLE filmler (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    ad       VARCHAR(100) NOT NULL UNIQUE,
    tur      VARCHAR(50)  NOT NULL,
    sure_dk  INT          NOT NULL CHECK (sure_dk BETWEEN 1 AND 400)
);

CREATE TABLE salonlar (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    ad            VARCHAR(50) NOT NULL UNIQUE,
    satir_sayisi  INT         NOT NULL CHECK (satir_sayisi BETWEEN 1 AND 26),
    sutun_sayisi  INT         NOT NULL CHECK (sutun_sayisi BETWEEN 1 AND 20)
);

CREATE TABLE seanslar (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    film_id     INT           NOT NULL,
    salon_id    INT           NOT NULL,
    tarih_saat  DATETIME      NOT NULL,
    fiyat       DECIMAL(8, 2) NOT NULL CHECK (fiyat > 0),
    UNIQUE (salon_id, tarih_saat),
    FOREIGN KEY (film_id)  REFERENCES filmler(id)  ON DELETE RESTRICT,
    FOREIGN KEY (salon_id) REFERENCES salonlar(id) ON DELETE RESTRICT
);

CREATE TABLE biletler (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    seans_id      INT          NOT NULL,
    koltuk_no     VARCHAR(4)   NOT NULL,
    musteri_adi   VARCHAR(100) NOT NULL,
    durum         ENUM('SATILDI', 'REZERVE') NOT NULL DEFAULT 'SATILDI',
    islem_zamani  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (seans_id, koltuk_no),
    FOREIGN KEY (seans_id) REFERENCES seanslar(id) ON DELETE RESTRICT
);


INSERT INTO filmler (ad, tur, sure_dk) VALUES
    ('Yıldızlararası', 'Bilim Kurgu', 169),
    ('Babam ve Oğlum', 'Dram', 108),
    ('Ters Yüz 2', 'Animasyon', 96);

INSERT INTO salonlar (ad, satir_sayisi, sutun_sayisi) VALUES
    ('Salon 1', 8, 12),
    ('Salon 2', 6, 10);

INSERT INTO seanslar (film_id, salon_id, tarih_saat, fiyat) VALUES
    (1, 1, '2026-12-20 14:00:00', 180.00),
    (2, 2, '2026-12-20 16:30:00', 150.00),
    (3, 1, '2026-12-20 20:00:00', 160.00);

INSERT INTO biletler (seans_id, koltuk_no, musteri_adi, durum) VALUES
    (1, 'A1', 'Ayşe Yılmaz', 'SATILDI'),
    (1, 'A2', 'Mehmet Kaya', 'SATILDI'),
    (1, 'D6', 'Zeynep Demir', 'REZERVE'),
    (2, 'C5', 'Ali Çelik', 'SATILDI');

