# Psikoloji Kulubu Etkinlik Kayit Sistemi

kayitlar = [
    {
        "katilimci_kodu": "K001",
        "etkinlik": "Stres Yönetimi Atölyesi",
        "tarih": "20.11.2026",
        "sure": 60
    },
    {
        "katilimci_kodu": "K002",
        "etkinlik": "Psikoloji Semineri",
        "tarih": "21.11.2026",
        "sure": 90
    }
]

def kayit_ekle(kayitlar, kod, etkinlik, tarih, sure):
    yeni_kayit = {
        "katilimci_kodu": kod,
        "etkinlik": etkinlik,
        "tarih": tarih,
        "sure": sure
    }
    kayitlar.append(yeni_kayit)
    return yeni_kayit 
kayit_ekle(kayitlar, "K003", "Empati Atölyesi", "22.11.2026", 45)
def kayit_listele(kayitlar):
    for kayit in kayitlar:
        print("Katılımcı:", kayit["katilimci_kodu"])
        print("Etkinlik:", kayit["etkinlik"])
        print("Tarih:", kayit["tarih"])
        print("Süre:", kayit["sure"], "dakika")
        print("--------------------")

def kayit_ara(kayitlar, kod):
    for kayit in kayitlar:
        if kayit["katilimci_kodu"] == kod:
            return kayit
    return None

def ozet_hesapla(kayitlar):
    toplam = 0
    for kayit in kayitlar:
        toplam += kayit["sure"]
    return toplam
while True:
    print("\nPSİKOLOJİ KULÜBÜ KAYIT SİSTEMİ")
    print("1. Yeni kayıt ekle")
    print("2. Kayıtları listele")
    print("3. Katılımcı ara")
    print("4. Toplam etkinlik süresi")
    print("5. Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        kod = input("Katılımcı kodu: ")
        etkinlik = input("Etkinlik adı: ")
        tarih = input("Tarih: ")
        try:
            sure = int(input("Süre (dakika): "))
            if sure <= 0:
                print("Süre pozitif olmalıdır.")
            else:
                kayit_ekle(kayitlar, kod, etkinlik, tarih, sure)
                print("Kayıt başarıyla eklendi.")
        except ValueError:
            print("Lütfen sayısal bir süre giriniz.")

    elif secim == "2":
        kayit_listele(kayitlar)

    elif secim == "3":
        kod = input("Aranacak katılımcı kodu: ")
        sonuc = kayit_ara(kayitlar, kod)
        if sonuc:
            kayit_listele([sonuc])
        else:
            print("Katılımcı bulunamadı.")

    elif secim == "4":
        print("Toplam süre:", ozet_hesapla(kayitlar), "dakika")

    elif secim == "5":
        print("Program kapatıldı.")
        break

    else:
        print("Geçersiz seçim. Tekrar deneyiniz.")