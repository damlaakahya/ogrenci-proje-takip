from flask import Flask, render_template, request, redirect, url_for, flash
from veritabani import baglanti_ac, veritabani_olustur

uygulama = Flask(__name__)
uygulama.secret_key = "proje-takip-anahtari"

DURUMLAR = ["Başlanmadı", "Devam Ediyor", "Tamamlandı"]


def projeleri_getir():
    baglanti = baglanti_ac()
    imlec = baglanti.cursor()
    imlec.execute(
        "SELECT id, baslik, aciklama, durum, olusturma_tarihi "
        "FROM projeler ORDER BY id DESC"
    )
    kayitlar = imlec.fetchall()
    baglanti.close()
    return kayitlar


@uygulama.route("/")
def ana_sayfa():
    proje_listesi = projeleri_getir()
    return render_template("ana_sayfa.html", projeler=proje_listesi, durumlar=DURUMLAR)


@uygulama.route("/ekle", methods=["POST"])
def proje_ekle():
    baslik = request.form.get("baslik", "").strip()
    aciklama = request.form.get("aciklama", "").strip()
    durum = request.form.get("durum", "Başlanmadı")

    if baslik == "":
        flash("Başlık boş bırakılamaz")
        return redirect(url_for("ana_sayfa"))

    baglanti = baglanti_ac()
    imlec = baglanti.cursor()
    imlec.execute(
        "INSERT INTO projeler (baslik, aciklama, durum, olusturma_tarihi) "
        "VALUES (?, ?, ?, date('now'))",
        (baslik, aciklama, durum)
    )
    baglanti.commit()
    baglanti.close()
    flash("Proje kaydedildi")
    return redirect(url_for("ana_sayfa"))


@uygulama.route("/durum_guncelle/<int:proje_id>", methods=["POST"])
def durum_guncelle(proje_id):
    yeni_durum = request.form.get("durum", "")

    if yeni_durum not in DURUMLAR:
        flash("Geçersiz durum")
        return redirect(url_for("ana_sayfa"))

    baglanti = baglanti_ac()
    imlec = baglanti.cursor()
    imlec.execute(
        "UPDATE projeler SET durum = ? WHERE id = ?",
        (yeni_durum, proje_id)
    )
    baglanti.commit()
    baglanti.close()
    flash("Durum güncellendi")
    return redirect(url_for("ana_sayfa"))


@uygulama.route("/sil/<int:proje_id>", methods=["POST"])
def proje_sil(proje_id):
    baglanti = baglanti_ac()
    imlec = baglanti.cursor()
    imlec.execute("DELETE FROM projeler WHERE id = ?", (proje_id,))
    baglanti.commit()
    baglanti.close()
    flash("Proje silindi")
    return redirect(url_for("ana_sayfa"))


if __name__ == "__main__":
    veritabani_olustur()
    uygulama.run(debug=True)
