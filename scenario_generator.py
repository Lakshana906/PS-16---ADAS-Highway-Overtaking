
from highway_simulator import simulate_highway
from sensor_fusion import sensor_fusion
from uncertainty_model import calculate_uncertainty
from risk_analyzer import analyze_risk
from warning_system import generate_warning


SCENARIOS = [
    "Normal",
    "Fog",
    "Rain",
    "Low Light",
    "Sensor Failure"
]


def run_scenarios():

    print("\n===== PS16 SCENARIO TESTING =====")

    for scenario in SCENARIOS:

        print("\n\n------------------------------")
        print("SCENARIO:", scenario)
        print("------------------------------")

        highway = simulate_highway(scenario)

        # Simulate an occluded oncoming vehicle in fog
        occluded = scenario == "Fog"

        fused = sensor_fusion(highway)

        uncertainty = calculate_uncertainty(
            highway,
            fused,
            occluded=occluded
        )

        risk = analyze_risk(
            highway,
            fused,
            uncertainty
        )

        print("Visibility:", highway["visibility"], "%")
        print("Risk:", risk["risk"])
        print("Recommendation:", risk["recommendation"])

        generate_warning(risk, uncertainty)


if __name__ == "__main__":
    run_scenarios()
