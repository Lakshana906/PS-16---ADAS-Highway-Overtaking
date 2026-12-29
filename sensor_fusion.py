
from camera_detector import camera_detection
from radar_detector import radar_detection
from highway_simulator import simulate_highway


def sensor_fusion(highway):

    camera_data = camera_detection(highway)
    radar_data = radar_detection(highway)

    fused_results = []

    for camera, radar in zip(camera_data, radar_data):

        camera_confidence = camera["confidence"]
        radar_confidence = highway["radar_reliability"]

        total_confidence = (
            camera_confidence + radar_confidence
        ) / 2

        fused_results.append({
            "object": camera["object"],
            "distance": radar["distance"],
            "speed": camera["speed"],
            "lane": camera["lane"],
            "relative_speed": radar["relative_speed"],
            "closing_speed": radar["closing_speed"],
            "ttc": radar["ttc"],
            "camera_detected": camera["detected"],
            "confidence": round(total_confidence, 2)
        })

    return fused_results


if __name__ == "__main__":

    highway = simulate_highway("Normal")

    results = sensor_fusion(highway)

    print("===== CAMERA + RADAR SENSOR FUSION =====")

    for item in results:
        print(item)