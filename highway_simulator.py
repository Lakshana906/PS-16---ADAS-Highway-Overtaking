
import random

def simulate_highway(scenario="Normal"):
    """Generate a simulated highway overtaking situation."""

    conditions = {
        "Normal": {
            "visibility": 100,
            "camera_reliability": 0.98,
            "radar_reliability": 0.98
        },
        "Fog": {
            "visibility": 30,
            "camera_reliability": 0.55,
            "radar_reliability": 0.90
        },
        "Rain": {
            "visibility": 50,
            "camera_reliability": 0.65,
            "radar_reliability": 0.80
        },
        "Low Light": {
            "visibility": 40,
            "camera_reliability": 0.60,
            "radar_reliability": 0.95
        },
        "Sensor Failure": {
            "visibility": 70,
            "camera_reliability": 0.0,
            "radar_reliability": 0.0
        }
    }

    condition = conditions[scenario]

    highway = {
        "scenario": scenario,
        "ego_vehicle": {
            "speed": 80,
            "lane": "Left"
        },
        "front_vehicle": {
            "distance": random.randint(25, 60),
            "speed": random.randint(50, 70),
            "lane": "Left"
        },
        "oncoming_vehicle": {
            "distance": random.randint(100, 180),
            "speed": random.randint(70, 100),
            "lane": "Right"
        },
        "visibility": condition["visibility"],
        "camera_reliability": condition["camera_reliability"],
        "radar_reliability": condition["radar_reliability"]
    }

    return highway


if __name__ == "__main__":
    data = simulate_highway("Normal")

    print("===== HIGHWAY SIMULATION =====")
    for key, value in data.items():
        print(key, ":", value)
