import sqlite3
from datetime import date


def baglanti_ac():
    baglanti = sqlite3.connect("proje_takip.db")
    return baglanti


def veritabani_olustur():
    baglanti = baglanti_ac()
    imlec = baglanti.cursor()
    imlec.execute(
        "CREATE TABLE IF NOT EXISTS projeler ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "baslik TEXT NOT NULL, "
        "aciklama TEXT, "
        "durum TEXT NOT NULL, "
        "olusturma_tarihi TEXT NOT NULL)"
    )
    baglanti.commit()
    baglanti.close()


def ornek_veri_ekle():
    baglanti = baglanti_ac()
    imlec = baglanti.cursor()
    imlec.execute("SELECT COUNT(*) FROM projeler")
    satir = imlec.fetchone()
    adet = satir[0]
    if adet == 0:
        bugun = date.today().isoformat()
        imlec.execute(
            "INSERT INTO projeler (baslik, aciklama, durum, olusturma_tarihi) "
            "VALUES (?, ?, ?, ?)",
            ("Örnek Proje", "Sistemin çalıştığını görmek için eklenmiş deneme kaydı.", "Devam Ediyor", bugun)
        )
        baglanti.commit()
    baglanti.close()


if __name__ == "__main__":
    veritabani_olustur()
    ornek_veri_ekle()
    print("Veritabanı hazır.")
