# SerOptik — Sistem Mimarisi

Bu doküman, SerOptik saha düğümünün donanım katmanlarını, haberleşme arayüzlerini, enerji yönetimini ve yazılım çalışma akışını özetler.

---

## 1. Genel Katmanlı Mimari

```text
[20W Güneş Paneli] ──> [Mexxsun PWM Şarj Kontrol] ──> [12V 7Ah Akü]
                                                            │
                                                  [DC-DC Buck (12V→5V)]
                                                            │
                                                            ▼
[Kamera Modülü 3 (IMX708)] ──(MIPI CSI-2)──> [   Raspberry Pi 5   ] ──(SPI/UART)──> [LoRa Modül] ──> Ağ Geçidi
[SHT31 Sıcaklık/Nem      ] ──(I2C Bus)────> [ (Uç İşlem Birimi)  ]
[MLX90614-DCC IR Sensör  ] ──(I2C Bus)────> [                    ]
```

---

## 2. Optik ve Görüntüleme Katmanı

- **Sensör:** Raspberry Pi Kamera Modülü 3 (**Sony IMX708**, 12 MP arka aydınlatmalı CMOS).
- **Bağlantı:** Raspberry Pi 5 üzerindeki 22-pin MIPI CSI-2 portuna (`CAM/DISP 1`) 22-pin'den 15-pin'e uyumlu kamera şerit kablosu ile bağlanır.
- **Odaklama ve Pozlama:** Faz algılamalı otomatik odaklama (PDAF) ve HDR modu ile sarı yapışkan tuzak üzerindeki 1–2 mm boyutlu zararlıların (beyaz sinek, thrips, kanatlı yaprak biti) günün farklı ışık koşullarında net görüntülenmesi sağlanır.
- **Yapılandırma:** `/boot/firmware/config.txt` içinde `camera_auto_detect=1` varsayılan ayarı ile `libcamera` / `picamera2` yığını tarafından doğrudan tanınır.

---

## 3. Sensör ve Haberleşme Katmanı

- **Sensirion SHT31 (I2C — Varsayılan Adres `0x44`):** Sera ortam sıcaklığı ve bağıl nem ölçümü.
- **MLX90614-DCC (I2C — Varsayılan Adres `0x5A`):** Temassız kızılötesi bitki yaprağı ve tuzak çevresi yüzey sıcaklığı ölçümü.
- **LoRa Alıcı-Verici:** Her ölçüm döngüsünde yalnızca özet telemetri (sıcaklık, nem, yüzey sıcaklığı, zaman damgası ve tespit sayımı) düşük bant genişliğiyle ağ geçidine iletilir.

---

## 4. Güç Bütçesi ve Otonomi

- **Birincil Kaynak:** 20W güneş paneli.
- **Şarj Yönetimi:** Mexxsun PWM solar şarj kontrol cihazı.
- **Depolama:** 12V 7Ah kuru tip akü (~84 Wh nominal kapasite).
- **Regülasyon:** DC-DC step-down (buck) dönüştürücü ile Raspberry Pi 5 için kararlı 5V besleme.
- **Çalışma Stratejisi:** Sürekli video akışı yerine zamanlanmış fotoğraf çekimi ve sensör örneklemesi uygulanarak güneşsiz koşullarda 48 saate kadar kesintisiz saha otonomisi hedeflenir.

---

## 5. Yazılım Akış Döngüsü

1. `src/main.py` belirlenen örnekleme periyodunda döngüyü başlatır.
2. `src/capture_image.py`, Kamera Modülü 3 (Sony IMX708) ile otomatik odaklama sonrası tarih-saat damgalı (`seroptik_YYYYMMDD_HHMMSS.jpg`) görüntüyü yerel depolamaya kaydeder.
3. `src/sensors.py`, SHT31 ve MLX90614-DCC sensörlerinden anlık çevre verilerini okur.
4. `src/telemetry.py`, ölçüm ve analiz özetini JSON/paket formatında LoRa modülü üzerinden iletir.
