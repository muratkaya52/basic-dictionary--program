import random
import json

DOSYA_ADI = "kelimeler.json"

def verileri_yukle():
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            return json.load(dosya)
    except FileNotFoundError:

        return {"apple": "elma", "book": "kitap"}

def verileri_kaydet(sozluk_verisi):
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        json.dump(sozluk_verisi, dosya, ensure_ascii=False, indent=4)

sozluk = verileri_yukle()


def kelime_ara():
    kelime = input("Aramak istediğiniz İngilizce kelime: ").lower().strip()
    anlam = sozluk.get(kelime)
    if anlam:
        print(f"-> {kelime.capitalize()}: {anlam}\n")
    else:
        print("Kelime bulunamadı!\n")

def kelime_ekle():
    ing = input("İngilizce Kelime Ekle: ").lower().strip()
    tr = input("Türkçe Karşılığı: ").replace("İ", "i").lower().strip()
    sozluk[ing] = tr
    verileri_kaydet(sozluk)
    print(f"'{ing}' Kelimesi başarıyla eklendi!")

def quiz_yap():
    if not sozluk:
        print("Sözlükte henüz kelime yok!\n")
        return

    soru_sayisi = min(5, len(sozluk))
    secilen_kelimeler = random.sample(list(sozluk.keys()), soru_sayisi)
    dogru_sayisi = 0

    print(f"\n--- {soru_sayisi} SORULUK QUİZ BAŞLADI ---")
    for i, sorulan in enumerate(secilen_kelimeler, 1):
        cevap = input(f"{i}/{soru_sayisi}. '{sorulan}' kelimesinin Türkçe karşılığı nedir?: ").replace("İ", "i").lower().strip()
        if cevap == sozluk[sorulan]:
            print("Tebrikler, doğru bildiniz!\n")
            dogru_sayisi += 1
        else:
            print(f"Yanlış. Doğru cevap: {sozluk[sorulan]}\n")

    puan = int((dogru_sayisi / soru_sayisi) * 100)
    print(f"Quiz bitti! {soru_sayisi} soruda {dogru_sayisi} doğru yaptınız. Puanınız: {puan}/100\n")

def kelime_sil():
    sil  = input("Silmek İstediğin Kelimeyi Gir: ").replace("İ", "i").lower().strip()
    if sil in sozluk:
        del sozluk[sil]
        verileri_kaydet(sozluk)
        print(f"'{sil}' kelimesi başarıyla silindi!")
    else:
        print("Geçersiz Kelime!")

def kelime_duzenle():
    duzenle = input("Düzenlemek istediğiniz kelimeyi giriniz: ").replace("İ", "i").lower().strip()
    if duzenle in sozluk:
        print(f"Mevcut Anlamı: {sozluk[duzenle]}\n")
        yeni_anlam= input("Yeni Türkçe karşılığı giriniz: ").replace("İ", "i").lower().strip()
        sozluk[duzenle] = yeni_anlam
        verileri_kaydet(sozluk)
        print("Kelimeniz Başarıyla Güncellendi!")
    else:
        print("Geçersiz Kelime!")

def kelimeleri_listele():
    if not sozluk:
        print("Sözlükte henüz kelime yok!\n")
        return

    print(f"\n--- TÜM KELİMELER ({len(sozluk)} Adet) ---")
    for i, (ing, tr) in enumerate(sorted(sozluk.items()), 1):
        print(f"{i}. {ing.capitalize()} -> {tr}")
    print()



while True:
    verileri_yukle()
    print("--- SÖZLÜK UYGULAMASI ---")
    print("1-) Kelime Ara")
    print("2-) Kelime Ekle")
    print("3-) Kelime Sil")
    print("4-) Kelime Düzelt")
    print("5-) Kelimeleri Listele")
    print("6-) Quiz Yap")
    print("7-) Çıkış")

    secim = int(input("Seciminizi Giriniz(1-6): "))
    if secim == 1:
        kelime_ara()
    elif secim == 2:
        kelime_ekle()
    elif secim == 3:
        kelime_sil()
    elif secim == 4:
        kelime_duzenle()
    elif secim == 5:
        kelimeleri_listele()
    elif secim == 6:
        quiz_yap()
    elif secim == 7:
        print("Programdan Çıkılıyor...")
        break
    else:
        print("Geçersiz Seçim, Tekrar Deneyiniz!\n")


