
def calculate_uncertainty(highway, fused_results, occluded=False):

    results = []

    visibility = highway["visibility"]
    camera_reliability = highway["camera_reliability"]
    radar_reliability = highway["radar_reliability"]

    for item in fused_results:

        camera_confidence = (
            camera_reliability * visibility / 100
        )

        radar_confidence = radar_reliability

        # Camera and radar confidence fusion
        confidence = (
            camera_confidence + radar_confidence
        ) / 2

        # Reduce confidence when an object is occluded
        if occluded and item["object"] == "Oncoming Vehicle":
            confidence *= 0.5

        uncertainty = 1 - confidence

        if confidence >= 0.80:
            status = "HIGH CONFIDENCE"
        elif confidence >= 0.50:
            status = "MEDIUM CONFIDENCE"
        else:
            status = "LOW CONFIDENCE"

        results.append({
            "object": item["object"],
            "confidence": round(confidence, 2),
            "uncertainty": round(uncertainty, 2),
            "status": status
        })

    return results


if __name__ == "__main__":

    from highway_simulator import simulate_highway
    from sensor_fusion import sensor_fusion

    highway = simulate_highway("Fog")

    fused = sensor_fusion(highway)

    results = calculate_uncertainty(
        highway,
        fused,
        occluded=True
    )

    print("===== UNCERTAINTY ANALYSIS =====")

    for item in results:
        print(item)
