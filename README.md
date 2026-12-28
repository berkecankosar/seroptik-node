# SerOptik — Akıllı Zararlı Tespit ve Tarımsal İzleme Düğümü

**SerOptik**, örtü altı tarımda (seralarda) **beyaz sinek**, **thrips** ve **kanatlı yaprak biti** gibi mikro ölçekli zararlıları erken evrede tespit etmek ve sera mikroklimasını eş zamanlı izlemek amacıyla geliştirilmiş, güneş enerjili ve açık kaynaklı bir saha düğümüdür.

> **Geliştirici Ekip:** Ankara Üniversitesi — Tarım Makineleri ve Teknolojileri Mühendisliği  
> **Üyeler:** Berkecan Koşar, Helin Özalp, Beyza Kartal  
> **Lisans:** MIT

---

## Temel Özellikler

- **Otomatik Odaklı & HDR Görüntüleme:** Raspberry Pi Kamera Modülü 3 (**Sony IMX708**, 12 MP) sensörünün faz algılamalı otomatik odaklama (PDAF) ve HDR desteği sayesinde değişen sera ışığında net yakın plan tuzak görüntüleri.
- **Mikroklima & Yüzey Sıcaklığı Algılama:** Sensirion **SHT31** (ortam sıcaklığı ve bağıl nem) ile **MLX90614-DCC** (temassız kızılötesi yaprak/yüzey sıcaklığı) sensör füzyonu.
- **Uzun Menzilli Düşük Güçlü İletişim:** **LoRa** haberleşme modülü ile düşük bant genişliğinde özet telemetri ve uyarı aktarımı.
- **Tam Otonom Güneş Enerjisi:** 20W güneş paneli, **Mexxsun PWM** solar şarj kontrol cihazı, 12V 7Ah akü ve DC-DC step-down (buck) dönüştürücü ile şebekeden bağımsız **48 saate kadar** kesintisiz çalışma.
- **Zaman Damgalı Kayıt:** Çekilen her görüntü tarih-saat damgalı benzersiz dosya adıyla saklanarak veri kaybı ve üzerine yazma önlenir.

---

## Konsept Mekanik Tasarım (Temsili Görsel)

![SerOptik Konsept Mekanik Tasarım - Temsili Görsel](docs/seroptik-konsept.jpg)

> *Not: Yukarıdaki şema, sistemin mekanik yerleşimini ve donanım mimarisini göstermek amacıyla hazırlanmış **temsili konsept görseldir**.*

---

## Donanım Özeti

| Bileşen | Model / Özellik | Görev |
| :--- | :--- | :--- |
| Ana İşlem Birimi | Raspberry Pi 5 | Kamera kontrolü, sensör okuma, uçta işleme ve telemetri |
| Kamera Modülü | Raspberry Pi Kamera Modülü 3 (Sony IMX708 – 12 MP) | Otomatik odak (PDAF) ve HDR ile zararlı görüntüleme |
| Ortam Sensörü | Sensirion SHT31 (I2C) | Ortam sıcaklığı ve bağıl nem ölçümü |
| IR Sensör | MLX90614-DCC (I2C) | Temassız yaprak/yüzey sıcaklığı ölçümü |
| Haberleşme | LoRa Alıcı-Verici Modül | Uzun menzilli telemetri aktarımı |
| Güç Sistemi | 20W Güneş Paneli + Mexxsun PWM + 12V 7Ah Akü + DC-DC Buck | 5V kararlı besleme ve 48 saat otonom çalışma |

---

## Depo Yapısı

```text
seroptik-node/
├── docs/
│   ├── SISTEM_MIMARISI.md    # Donanım bağlantıları, güç bütçesi ve yazılım akışı
│   └── MALZEME_LISTESI.md    # Birim düğüm malzeme listesi (BOM)
├── src/
│   ├── main.py               # Ana zamanlayıcı ve orkestrasyon döngüsü
│   ├── capture_image.py      # Kamera Modülü 3 (Sony IMX708) görüntü yakalama modülü
│   ├── sensors.py            # SHT31 ve MLX90614-DCC I2C sensör okuma modülü
│   └── telemetry.py          # LoRa veri paketleme ve iletim modülü
├── requirements.txt          # Python bağımlılıkları
├── LICENSE                   # MIT Lisansı
└── README.md                 # Proje tanıtımı ve kurulum rehberi
```

---

## Hızlı Kurulum (Raspberry Pi 5)

1. **Kamera ve I2C Arayüzünü Etkinleştirin:**
   Raspberry Pi OS üzerinde `/boot/firmware/config.txt` dosyasında `camera_auto_detect=1` ayarının aktif olduğundan emin olun (Kamera Modülü 3 / Sony IMX708 otomatik algılanır). I2C arayüzünü `sudo raspi-config` üzerinden etkinleştirin.

2. **Kamerayı Doğrulayın:**
   ```bash
   rpicam-hello --list-cameras
   ```
   Çıktıda `imx708` sensörünün listelendiğini doğrulayın.

3. **Bağımlılıkları Yükleyin ve Çalıştırın:**
   ```bash
   git clone https://github.com/berkecankosar/seroptik-node.git
   cd seroptik-node
   pip install -r requirements.txt
   python3 src/main.py
   ```
