# SerOptik — Birim Düğüm Malzeme Listesi (BOM)

Bu liste, tek bir SerOptik akıllı zararlı tespit ve tarımsal izleme düğümünün kurulumu için gereken temel donanım bileşenlerini içerir.

| # | Bileşen | Model / Teknik Özellik | Adet | Sistemdeki Görevi |
| :-: | :--- | :--- | :-: | :--- |
| 1 | Ana İşlem Birimi | Raspberry Pi 5 | 1 | Gömülü işlem, görüntü yakalama, sensör ve telemetri yönetimi |
| 2 | Kamera Modülü | Raspberry Pi Kamera Modülü 3 (Sony IMX708 – 12 MP, PDAF, HDR) | 1 | Sarı yapışkan tuzak üzerindeki mikro zararlıların yüksek çözünürlüklü görüntülenmesi |
| 3 | Kamera Bağlantı Kablosu | Raspberry Pi 5 Uyumlu 22-pin → 15-pin MIPI CSI-2 Şerit Kablo | 1 | Kamera Modülü 3 ile Raspberry Pi 5 arası yüksek hızlı veri bağlantısı |
| 4 | Depolama | microSD Kart (En az 32 GB, Class 10 / A2) | 1 | İşletim sistemi, Python yazılımı ve zaman damgalı görüntü arşivi |
| 5 | Ortam Sensörü | Sensirion SHT31 (I2C) | 1 | Sera içi ortam sıcaklığı ve bağıl nem ölçümü |
| 6 | Kızılötesi Sıcaklık Sensörü | MLX90614-DCC (I2C, Dar Görüş Açılı IR) | 1 | Temassız bitki yaprağı ve yüzey sıcaklığı ölçümü |
| 7 | Haberleşme Modülü | LoRa Alıcı-Verici Modül + Anten | 1 | Sera içi uzun menzilli, düşük güç tüketimli telemetri aktarımı |
| 8 | Güneş Paneli | 20W Solar Panel | 1 | Şebekeden bağımsız yenilenebilir enerji üretimi |
| 9 | Solar Şarj Kontrol Cihazı | Mexxsun PWM Solar Şarj Kontrol Cihazı | 1 | Güneş panelinden aküye güvenli ve regüle şarj yönetimi |
| 10 | Akü | 12V 7Ah Kuru Tip Akü | 1 | 48 saate kadar kesintisiz çalışma için enerji depolama |
| 11 | Voltaj Dönüştürücü | DC-DC Step-Down (Buck) Modül (12V → 5V, Yüksek Akım) | 1 | Raspberry Pi 5 ve çevre birimleri için kararlı 5V besleme |
| 12 | Tuzak ve Muhafaza | Sarı Yapışkan Tuzak + Nem Korumalı Saha Kutusu + Bağlantı Aparatları | 1 Set | Uçan zararlıların yakalanması ve elektroniğin sera koşullarından korunması |
