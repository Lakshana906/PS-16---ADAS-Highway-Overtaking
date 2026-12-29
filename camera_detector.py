def camera_detection(highway):
    """Simulate camera-based vehicle detection."""

    reliability = highway["camera_reliability"]
    visibility = highway["visibility"]

    detections = []

    vehicles = [
        ("Front Vehicle", highway["front_vehicle"]),
        ("Oncoming Vehicle", highway["oncoming_vehicle"])
    ]

    for name, vehicle in vehicles:

        detected = reliability >= 0.5 and visibility >= 20

        detections.append({
            "object": name,
            "distance": vehicle["distance"],
            "speed": vehicle["speed"],
            "lane": vehicle["lane"],
            "detected": detected,
            "confidence": reliability * (visibility / 100)
        })

    return detections


if __name__ == "__main__":
    from highway_simulator import simulate_highway

    highway = simulate_highway("Normal")
    results = camera_detection(highway)

    print("===== CAMERA DETECTION =====")

    for item in results:
        print(item)
