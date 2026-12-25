"""
SerOptik - Sony IMX378 Kamera Çekim ve GPIO LED Kontrol Modülü
Fotoğrafların üzerine yazılmasını önlemek için ISO tarih-saat damgalı adlandırma kullanır.
"""

from datetime import datetime
from pathlib import Path
import time

LED_GPIO_PIN = 17


def set_led(state: bool, simulate: bool = False) -> None:
    """5V gün ışığı LED aydınlatmayı GPIO üzerinden açar/kapatır."""
    if simulate:
        print(f"[SIM] LED -> {'AÇIK' if state else 'KAPALI'}")
        return
    try:
        from gpiozero import OutputDevice
        led = OutputDevice(LED_GPIO_PIN)
        led.on() if state else led.off()
    except ImportError:
        print("[UYARI] gpiozero bulunamadı; LED kontrolü atlandı.")


def capture_trap_image(output_dir: str = "data/samples", simulate: bool = False) -> Path:
    """Sarı yapışkan tuzaktan ISO tarih-saat damgalı yüksek çözünürlüklü görüntü alır."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    image_path = out_path / f"{timestamp}.jpg"

    set_led(True, simulate=simulate)
    time.sleep(0.5)  # Aydınlatma ve pozlama kararlılığı için bekleme

    try:
        if simulate:
            image_path.write_text(f"SIMULATED_IMX378_IMAGE_{timestamp}\n", encoding="utf-8")
            print(f"[SIM] Görüntü kaydedildi: {image_path}")
        else:
            from picamera2 import Picamera2
            picam2 = Picamera2()
            config = picam2.create_still_configuration(main={"size": (4056, 3040)})
            picam2.configure(config)
            picam2.start()
            time.sleep(1.0)
            picam2.capture_file(str(image_path))
            picam2.stop()
            print(f"[OK] IMX378 görüntüsü kaydedildi: {image_path}")
    finally:
        set_led(False, simulate=simulate)

    return image_path


if __name__ == "__main__":
    capture_trap_image(simulate=True)
