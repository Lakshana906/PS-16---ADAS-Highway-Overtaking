
import time

from highway_simulator import simulate_highway
from sensor_fusion import sensor_fusion
from uncertainty_model import calculate_uncertainty
from risk_analyzer import analyze_risk


def evaluate_system():

    scenarios = [
        "Normal",
        "Fog",
        "Rain",
        "Low Light",
        "Sensor Failure"
    ]

    total = 0
    correct = 0
    warning_count = 0
    total_latency = 0

    print("\n===== PS16 SYSTEM EVALUATION =====")

    for scenario in scenarios:

        start = time.perf_counter()

        highway = simulate_highway(scenario)

        fused = sensor_fusion(highway)

        uncertainty = calculate_uncertainty(
            highway,
            fused,
            occluded=(scenario == "Fog")
        )

        risk = analyze_risk(
            highway,
            fused,
            uncertainty
        )

        # Expected result for these demonstration scenarios
        expected_high_risk = scenario in [
            "Fog",
            "Rain",
            "Low Light",
            "Sensor Failure"
        ]

        actual_high_risk = risk["risk"] == "HIGH"

        if actual_high_risk == expected_high_risk:
            correct += 1

        if actual_high_risk:
            warning_count += 1

        latency = (time.perf_counter() - start) * 1000
        total_latency += latency
        total += 1

        print("\nScenario:", scenario)
        print("Risk:", risk["risk"])
        print("Expected High Risk:", expected_high_risk)
        print("Correct:", actual_high_risk == expected_high_risk)
        print("Latency:", round(latency, 3), "ms")

    accuracy = (correct / total) * 100
    warning_rate = (warning_count / total) * 100
    average_latency = total_latency / total

    print("\n===== EVALUATION SUMMARY =====")
    print("Total Scenarios:", total)
    print("Correct Classifications:", correct)
    print("Classification Accuracy:", round(accuracy, 2), "%")
    print("High Risk Warning Rate:", round(warning_rate, 2), "%")
    print("Average Processing Latency:", round(average_latency, 3), "ms")


if __name__ == "__main__":
    evaluate_system()
