
def generate_warning(risk_result, uncertainty_results):

    risk = risk_result["risk"]
    recommendation = risk_result["recommendation"]

    print("\n===== DRIVER WARNING SYSTEM =====")

    if risk == "HIGH":
        print("[DANGER] HIGH RISK DETECTED")
        print("ACTION:", recommendation)

    elif risk == "MEDIUM":
        print("[CAUTION] POTENTIAL HAZARD")
        print("ACTION:", recommendation)

    else:
        print("[INFO] LOW ESTIMATED RISK")
        print("ACTION:", recommendation)

    print("\n===== SENSOR CONFIDENCE =====")

    for item in uncertainty_results:
        print(
            item["object"],
            "- Confidence:", str(item["confidence"] * 100) + "%",
            "- Uncertainty:", str(item["uncertainty"] * 100) + "%"
        )

    print("\n===== EXPLANATION =====")

    if risk_result["reasons"]:
        for reason in risk_result["reasons"]:
            print("-", reason)
    else:
        print("No major simulated hazards identified.")

    print("\nAlways verify road conditions and follow traffic rules.")


if __name__ == "__main__":

    from highway_simulator import simulate_highway
    from sensor_fusion import sensor_fusion
    from uncertainty_model import calculate_uncertainty
    from risk_analyzer import analyze_risk

    highway = simulate_highway("Fog")

    fused = sensor_fusion(highway)

    uncertainty = calculate_uncertainty(
        highway, fused, occluded=True
    )

    risk = analyze_risk(
        highway, fused, uncertainty
    )

    generate_warning(risk, uncertainty)
