"""
SerOptik - Görüntü Yakalama Modülü
Donanım: Raspberry Pi 5 + Raspberry Pi Kamera Modülü 3 (Sony IMX708, 12 MP)
Özellikler: Faz algılamalı otomatik odaklama (PDAF), HDR desteği ve tarih-saat damgalı kayıt.
"""

from datetime import datetime
from pathlib import Path
import time

try:
    from picamera2 import Picamera2
    from libcamera import controls
except ImportError:
    Picamera2 = None
    controls = None


def capture_trap_image(output_dir: str = "data/captures", enable_hdr: bool = False) -> Path:
    """
    Raspberry Pi Kamera Modülü 3 (Sony IMX708) ile otomatik odaklama yaparak
    tarih-saat damgalı yüksek çözünürlüklü tuzak görüntüsü kaydeder.
    """
    save_path = Path(output_dir)
    save_path.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    image_file = save_path / f"seroptik_{timestamp}.jpg"

    if Picamera2 is None:
        raise RuntimeError(
            "picamera2 kütüphanesi bulunamadı. Raspberry Pi OS üzerinde 'python3-picamera2' paketini kurun."
        )

    picam2 = Picamera2()
    config = picam2.create_still_configuration(main={"size": (4608, 2592)})
    picam2.configure(config)

    if enable_hdr and controls is not None and hasattr(controls, "HdrModeEnum"):
        picam2.set_controls({"HdrMode": controls.HdrModeEnum.SingleExposure})

    picam2.start()
    time.sleep(1.0)

    # IMX708 otomatik odaklama (PDAF) döngüsü
    if controls is not None:
        picam2.set_controls({"AfMode": controls.AfModeEnum.Auto})
        picam2.autofocus_cycle()

    picam2.capture_file(str(image_file))
    picam2.stop()
    picam2.close()

    return image_file


if __name__ == "__main__":
    saved = capture_trap_image()
    print(f"Görüntü kaydedildi: {saved}")
