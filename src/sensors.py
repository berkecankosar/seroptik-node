"""
SerOptik - I2C Sensör Okuma Modülü
Sensirion SHT31 (Hava Sıcaklığı & Bağıl Nem) ve MLX90614-DCC (Temassız IR Sıcaklık).
"""

from dataclasses import dataclass
import random


@dataclass
class EnvironmentReading:
    air_temp_c: float
    humidity_pct: float
    ir_canopy_temp_c: float


def read_environment_sensors(simulate: bool = False) -> EnvironmentReading:
    """SHT31 ve MLX90614-DCC sensörlerinden anlık çevre verilerini okur."""
    if simulate:
        return EnvironmentReading(
            air_temp_c=round(random.uniform(21.0, 29.0), 2),
            humidity_pct=round(random.uniform(55.0, 82.0), 2),
            ir_canopy_temp_c=round(random.uniform(20.0, 28.0), 2),
        )

    # Gerçek I2C okuma (Raspberry Pi 5 üzerinde adafruit-circuitpython kütüphaneleri ile)
    import board
    import busio
    import adafruit_sht31d
    import adafruit_mlx90614

    i2c = busio.I2C(board.SCL, board.SDA, frequency=100000)
    sht31 = adafruit_sht31d.SHT31D(i2c, address=0x44)
    mlx = adafruit_mlx90614.MLX90614(i2c, address=0x5A)

    return EnvironmentReading(
        air_temp_c=round(float(sht31.temperature), 2),
        humidity_pct=round(float(sht31.relative_humidity), 2),
        ir_canopy_temp_c=round(float(mlx.object_temperature), 2),
    )
