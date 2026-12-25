"""
SerOptik - Görev Döngüsü (Duty-Cycle) Ana Çalışma Betiği
Akış: LED Aç -> IMX378 Çekim -> LED Kapat -> SHT31 & MLX90614 Oku -> Edge AI -> LoRa Gönder
"""

import argparse
from capture_image import capture_trap_image
from sensors import read_environment_sensors
from telemetry import build_telemetry_payload


def run_edge_inference(image_path: str, simulate: bool = False) -> dict[str, int]:
    """
    Kenar yapay zekâ (YOLOv8/YOLO11 ONNX) çıkarım kancası.
    Eğitilmiş model ağırlıkları İP3 aşamasında eklenecektir.
    """
    if simulate:
        return {"whitefly": 4, "thrips": 2, "aphid": 0}
    # TODO (İP3): ONNX Runtime ile eğitilmiş seroptik_yolo.onnx modelini yükle
    return {"whitefly": 0, "thrips": 0, "aphid": 0}


def main() -> None:
    parser = argparse.ArgumentParser(description="SerOptik saha düğümü görev döngüsü")
    parser.add_argument("--node-id", default="SEROPTIK-001", help="Düğüm kimliği")
    parser.add_argument("--simulate", action="store_true", help="Donanım olmadan simülasyon modu")
    args = parser.parse_args()

    image_path = capture_trap_image(simulate=args.simulate)
    env = read_environment_sensors(simulate=args.simulate)
    pest_counts = run_edge_inference(str(image_path), simulate=args.simulate)

    packet = build_telemetry_payload(
        node_id=args.node_id,
        image_name=image_path.name,
        pest_counts=pest_counts,
        air_temp_c=env.air_temp_c,
        humidity_pct=env.humidity_pct,
        ir_canopy_temp_c=env.ir_canopy_temp_c,
    )
    print("[LoRa TX Paket]:", packet)


if __name__ == "__main__":
    main()
