# SerOptik – Akıllı Zararlı Tespit ve Tarımsal İzleme Sistemi

**SerOptik**, örtü altı (sera) tarımında ciddi verim kayıplarına yol açan **beyaz sinek** (*Bemisia tabaci*), **thrips** (*Frankliniella occidentalis*) ve **kanatlı yaprak biti** (*Aphididae*) gibi uçan zararlıları erken aşamada tespit eden, şebekeden bağımsız (güneş enerjili) bir kenar yapay zekâ (Edge AI) ve akıllı tuzak düğümüdür.

## Temel Özellikler

- **Yüksek Çözünürlüklü Kenar Görüntüleme:** Raspberry Pi 5 ve 12.3 MP **Sony IMX378** kamera modülü ile sarı yapışkan tuzak üzerinden sabit odaklı makro çekimler.
- **Kontrollü Aydınlatma:** GPIO kontrollü 5V gün ışığı LED ile sera içi ışık değişimlerinden bağımsız tutarlı görüntü kalitesi.
- **Çoklu Sensör Füzyonu:** **Sensirion SHT31** (hava sıcaklığı ve bağıl nem) ile **MLX90614-DCC** (temassız IR bitki/ortam sıcaklığı) verilerini tuzak sayımlarıyla birleştirerek hem topraklı hem topraksız (hidroponik) seralarda salgın risk analizi.
- **Düşük Güçlü Uzun Menzil Haberleşme:** Ham görüntüler yerine yalnızca işlenmiş telemetri paketlerinin **868 MHz LoRa** üzerinden ağ geçidine aktarılması.
- **Görev Döngülü (Duty-Cycle) Enerji Otonomisi:** Harici RTC zamanlayıcı, 20W 12V güneş paneli, Mexxsun PWM solar şarj kontrol cihazı ve 12V 7Ah akü ile güneşsiz/bulutlu havada **≥ 48 saat** kesintisiz çalışma.

---

## Sistem Mimarisi (Özet)

```mermaid
flowchart LR
    A[Sony IMX378 12.3 MP + 5V LED] --> D[Raspberry Pi 5 / Edge AI]
    B[Sensirion SHT31 - I2C] --> D
    C[MLX90614-DCC IR - I2C] --> D
    P[20W Solar + Mexxsun PWM + 12V 7Ah Akü + DC-DC 5V/5A + RTC] --> D
    D -->|YOLOv8/11 ONNX + Risk Skoru| E[868 MHz LoRa Modülü]
    E -->|AES-128 Şifreli Paket| F[LoRa Ağ Geçidi / Gateway]
    F -->|MQTT / REST API - TLS| G[Bulut Sunucu & Web/Mobil Panel]
```

Detaylı mimari, pin bağlantıları, enerji bütçesi ve haberleşme protokolü için: [`docs/SISTEM_MIMARISI.md`](docs/SISTEM_MIMARISI.md)

---

## Depo Yapısı

```text
seroptik-node/
├── README.md                   # Proje özeti ve kurulum rehberi
├── requirements.txt            # Python bağımlılıkları
├── LICENSE                     # MIT Lisansı
├── docs/
│   ├── SISTEM_MIMARISI.md      # Donanım, yazılım, AI, güç ve güvenlik mimarisi
│   └── MALZEME_LISTESI.md      # Güncel malzeme listesi (BOM)
├── src/
│   ├── main.py                 # Görev döngüsü ana çalışma betiği
│   ├── capture_image.py        # ISO tarih-saat damgalı IMX378 çekim + LED kontrolü
│   ├── sensors.py              # SHT31 ve MLX90614-DCC I2C okuma modülü
│   └── telemetry.py            # Risk skoru hesaplama ve LoRa paket hazırlama
└── data/
    └── samples/                # Test çekimleri (yerel kayıt klasörü)
```

---

## Kurulum ve Çalıştırma (Raspberry Pi 5)

```bash
# 1. Depoyu klonlayın
git clone https://github.com/KULLANICI_ADINIZ/seroptik-node.git
cd seroptik-node

# 2. Sanal ortam oluşturun ve bağımlılıkları yükleyin
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Tek bir görev döngüsünü test edin (donanım yoksa simülasyon modunda çalışır)
python3 src/main.py --simulate
```

---

## Ekip

Ankara Üniversitesi Ziraat Fakültesi – Tarım Makineleri ve Teknolojileri Mühendisliği (1. Sınıf)

- **Berkecan Koşar** – Gömülü Sistemler ve Teknik Lider
- **Helin Özalp** – Ürün Geliştirme ve Tarımsal Analiz
- **Beyza Kartal** – Proje Yönetimi ve Saha Koordinasyonu

## Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.
