"""
SerOptik - Salgın Risk Skoru ve LoRa Telemetri Paketleyici
"""

from datetime import datetime, timezone
import json
from typing import Dict


def calculate_risk_score(pest_counts: Dict[str, int], air_temp_c: float, humidity_pct: float) -> tuple[float, str]:
    """Zararlı sayımı ve sera sıcaklık/nem verilerine göre 0-1 arası risk skoru üretir."""
    total_pests = sum(pest_counts.values())
    pest_factor = min(total_pests / 20.0, 1.0)

    # Beyaz sinek ve thrips için yüksek üreme aralığı: 22-30°C ve %55-80 nem
    temp_factor = 1.0 if 22.0 <= air_temp_c <= 30.0 else 0.5
    hum_factor = 1.0 if 55.0 <= humidity_pct <= 80.0 else 0.6

    score = round(0.65 * pest_factor + 0.20 * temp_factor + 0.15 * hum_factor, 2)
    if score >= 0.70:
        level = "YUKSEK"
    elif score >= 0.40:
        level = "ORTA"
    else:
        level = "DUSUK"
    return score, level


def build_telemetry_payload(
    node_id: str,
    image_name: str,
    pest_counts: Dict[str, int],
    air_temp_c: float,
    humidity_pct: float,
    ir_canopy_temp_c: float,
    battery_v: float = 12.6,
) -> str:
    """LoRa ağ geçidine gönderilecek JSON telemetri paketini oluşturur."""
    risk_score, risk_level = calculate_risk_score(pest_counts, air_temp_c, humidity_pct)
    payload = {
        "node_id": node_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "image_file": image_name,
        "pests": pest_counts,
        "environment": {
            "air_temp_c": air_temp_c,
            "humidity_pct": humidity_pct,
            "ir_canopy_temp_c": ir_canopy_temp_c,
        },
        "power": {
            "battery_v": battery_v,
        },
        "risk_score": risk_score,
        "risk_level": risk_level,
    }
    return json.dumps(payload, ensure_ascii=False)
