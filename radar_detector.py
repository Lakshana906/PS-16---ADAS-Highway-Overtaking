
def radar_detection(highway):
    """Simulate radar-based distance and speed measurements."""

    ego_speed = highway["ego_vehicle"]["speed"]

    vehicles = [
        ("Front Vehicle", highway["front_vehicle"]),
        ("Oncoming Vehicle", highway["oncoming_vehicle"])
    ]

    detections = []

    for name, vehicle in vehicles:

        relative_speed = ego_speed - vehicle["speed"]

        # Closing speed is positive when distance is decreasing
        if name == "Oncoming Vehicle":
            closing_speed = ego_speed + vehicle["speed"]
        else:
            closing_speed = relative_speed

        distance = vehicle["distance"]

        if closing_speed > 0:
            ttc = distance / (closing_speed / 3.6)
        else:
            ttc = float("inf")

        detections.append({
            "object": name,
            "distance": distance,
            "relative_speed": relative_speed,
            "closing_speed": closing_speed,
            "ttc": round(ttc, 2)
        })

    return detections


if __name__ == "__main__":
    from highway_simulator import simulate_highway

    highway = simulate_highway("Normal")
    results = radar_detection(highway)

    print("===== RADAR DETECTION =====")

    for item in results:
        print(item)
