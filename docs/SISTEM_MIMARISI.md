# SerOptik – Sistem Mimari Dokümantasyonu

Bu doküman, **SerOptik** akıllı zararlı tespit ve tarımsal izleme düğümünün donanım, yazılım, yapay zekâ, enerji yönetimi, haberleşme ve veri güvenliği mimarisini açıklar.

---

## 1. Katmanlı Sistem Mimarisi (Girdi – İşlem – Çıktı)

```mermaid
flowchart TB
    subgraph Girdi["1. Girdi Katmanı (Saha Düğümü)"]
        CAM["Sony IMX378 (12.3 MP) - CSI-2"]
        LED["5V Gün Işığı LED - GPIO"]
        SHT["Sensirion SHT31 (Sıcaklık & Nem) - I2C"]
        IR["MLX90614-DCC (Temassız IR Sıcaklık) - I2C"]
    end

    subgraph Islem["2. İşlem Katmanı (Raspberry Pi 5)"]
        CAP["capture_image.py (ISO Tarih-Saat Damgalı Çekim)"]
        PRE["OpenCV Ön İşleme (Kırpma / Normalizasyon)"]
        AI["YOLOv8 / YOLO11 (ONNX / NCNN)"]
        FUS["Sensör Füzyonu & Risk Skoru Motoru"]
    end

    subgraph Cikti["3. Çıktı & Haberleşme Katmanı"]
        LORA["868 MHz LoRa Verici (AES-128)"]
        GW["Merkezi LoRa Ağ Geçidi (50+ Düğüm)"]
        CLOUD["Bulut API (MQTT/REST - TLS)"]
        UI["Web / Mobil Üretici Paneli + Human-in-the-Loop Onay"]
    end

    LED --> CAM
    CAM --> CAP --> PRE --> AI --> FUS
    SHT --> FUS
    IR --> FUS
    FUS --> LORA --> GW --> CLOUD --> UI
```

---

## 2. Donanım Arayüz ve Pin Bağlantı Planı

| Bileşen | Arayüz | Raspberry Pi 5 Bağlantısı | Açıklama |
| :--- | :--- | :--- | :--- |
| **Sony IMX378 (12.3 MP)** | MIPI CSI-2 | CAM/DISP 0 | Sabit odak kalibrasyonlu makro tuzak çekimi |
| **Sensirion SHT31** | I2C (`0x44`) | GPIO 2 (SDA), GPIO 3 (SCL) | Hava sıcaklığı (±0,2°C) ve bağıl nem (±%2 RH) |
| **MLX90614-DCC** | I2C (`0x5A`) | GPIO 2 (SDA), GPIO 3 (SCL) | Temassız bitki/ortam IR sıcaklığı (0,01°C) |
| **5V Gün Işığı LED** | GPIO + MOSFET | GPIO 17 | Yalnızca çekim anında (~2 sn) açılır |
| **868 MHz LoRa Modülü** | SPI / UART | SPI0 (GPIO 8–11) veya UART0 | Düşük güç, 1–3 km sera/tarla menzili |
| **Harici RTC Zamanlayıcı** | Güç Anahtarı | 5V Besleme Hattı | Çekimler arasında Pi 5 gücünü keser |

---

## 3. Enerji Bütçesi ve 48 Saat Otonomi Hesabı

Raspberry Pi 5 sürekli açık kaldığında yüksek güç (~5–6 W) çektiği için sistem **görev döngüsü (duty-cycle)** ile çalıştırılır:

- **Çekim Sıklığı:** Günde 12 kez (2 saatte bir)
- **Aktif Kalma Süresi:** Çekim başına ~2 dakika (açılış + LED + çekim + AI çıkarımı + LoRa gönderimi + güvenli kapanış)
- **Günlük Aktif Süre:** $12 \times 2\text{ dk} = 24\text{ dk} = 0,4\text{ saat}$
- **Aktif Tüketim:** $0,4\text{ sa} \times 6\text{ W} = 2,4\text{ Wh/gün}$
- **Bekleme, Sensör ve Dönüştürücü Kayıpları Dahil Toplam:** $\approx 5\text{ Wh/gün}$
- **Emniyet Paylı Tasarım Tüketimi (2x):** **~10 Wh/gün** (Ortalama güç $\approx 0,42\text{ W}$)

### Güç Depolama ve Şarj Donanımı
- **Güneş Paneli:** 20W 12V Monokristal Panel
- **Şarj Kontrol:** Mexxsun PWM Solar Şarj Kontrol Cihazı
- **Voltaj Regülatörü:** 5V / 5A DC-DC Step-Down (Buck) Modül
- **Akü:** 12V 7Ah ($12\text{ V} \times 7\text{ Ah} = 84\text{ Wh}$)
- **Kullanılabilir Kapasite (%50 Deşarj Derinliği – DoD):** **42 Wh**
- **48 Saat Güneşsiz Tüketim:** $2\text{ gün} \times 10\text{ Wh/gün} = 20\text{ Wh} < 42\text{ Wh}$ ✅

---

## 4. Yapay Zekâ ve Hatalı Çıktı Yönetimi (Human-in-the-Loop)

- **Hedef Sınıflar:** `whitefly` (beyaz sinek), `thrips` (thrips), `aphid` (kanatlı yaprak biti).
- **Model Mimarisi:** Raspberry Pi 5 CPU üzerinde düşük gecikmeli çıkarım için ONNX veya NCNN formatına dönüştürülmüş **YOLOv8n / YOLO11n**.
- **Hedef Metrik:** $\text{mAP@0.5} \ge 0,88$.
- **Belirsiz Tespit Yönetimi:** Güven skoru **%65'in altında** kalan tespitler otomatik olarak düşük boyutlu kırpılmış görsel (crop) şeklinde ziraat mühendisi / kullanıcı doğrulama kuyruğuna alınır. Onaylanan etiketler sonraki model eğitim döngüsüne eklenir.

---

## 5. Telemetri Veri Paketi (JSON Şeması)

Ağ geçidi üzerinden buluta aktarılan standart paket yapısı:

```json
{
  "node_id": "SEROPTIK-001",
  "timestamp": "2026-12-25T13:00:00+03:00",
  "image_file": "2026-12-25_13-00-00.jpg",
  "pests": {
    "whitefly": 4,
    "thrips": 2,
    "aphid": 0
  },
  "environment": {
    "air_temp_c": 24.6,
    "humidity_pct": 68.2,
    "ir_canopy_temp_c": 23.8
  },
  "power": {
    "battery_v": 12.65
  },
  "risk_score": 0.42,
  "risk_level": "ORTA"
}
```

---

## 6. Veri Güvenliği, KVKK ve Fiziksel Dayanıklılık

- **KVKK Yaklaşımı:** Düğüm yalnızca tarımsal sensör ve sarı tuzak görüntüleri işler; kişisel biyometrik veya kamera görüntüsü kaydetmez. Kullanıcı hesap/konum verileri açık rıza ile minimum düzeyde tutulur.
- **Haberleşme Güvenliği:** LoRa katmanında **AES-128** şifreleme, bulut API katmanında **TLS 1.3** ve rol tabanlı erişim kontrolü (**RBAC**) uygulanır.
- **Saha Koruması:** Sera içi yüksek nem ve yoğuşmaya karşı **IP65** sızdırmaz muhafaza, PTFE filtreli/yoğuşma korumalı SHT31 yuvası ve 3B baskı sabit odak lens tutucu kullanılır.
