
def analyze_risk(highway, fused_results, uncertainty_results):

    oncoming = next(
        item for item in fused_results
        if item["object"] == "Oncoming Vehicle"
    )

    front = next(
        item for item in fused_results
        if item["object"] == "Front Vehicle"
    )

    oncoming_uncertainty = next(
        item for item in uncertainty_results
        if item["object"] == "Oncoming Vehicle"
    )

    reasons = []

    sensor_failure = (
        highway["camera_reliability"] == 0
        or highway["radar_reliability"] == 0
    )

    if sensor_failure:
        reasons.append("Sensor failure detected")

    if oncoming_uncertainty["confidence"] < 0.5:
        reasons.append("Low confidence in oncoming vehicle detection")

    if highway["visibility"] < 50:
        reasons.append("Restricted visibility")

    if oncoming["ttc"] <= 5:
        reasons.append("Oncoming vehicle is approaching rapidly")

    if front["ttc"] <= 3:
        reasons.append("Insufficient time to respond to front vehicle")

    if sensor_failure:
        risk = "HIGH"
        recommendation = (
            "SENSOR FAILURE - OVERTAKING NOT RECOMMENDED"
        )

    elif reasons:
        risk = "HIGH"
        recommendation = "OVERTAKING NOT RECOMMENDED"

    elif oncoming["ttc"] <= 10 or highway["visibility"] < 80:
        risk = "MEDIUM"
        recommendation = "CAUTION - DO NOT OVERTAKE YET"

    else:
        risk = "LOW"
        recommendation = (
            "CONDITIONS APPEAR CLEAR - VERIFY BEFORE OVERTAKING"
        )

    return {
        "risk": risk,
        "recommendation": recommendation,
        "reasons": reasons
    }


if __name__ == "__main__":

    from highway_simulator import simulate_highway
    from sensor_fusion import sensor_fusion
    from uncertainty_model import calculate_uncertainty

    highway = simulate_highway("Fog")

    fused = sensor_fusion(highway)

    uncertainty = calculate_uncertainty(
        highway, fused, occluded=True
    )

    result = analyze_risk(
        highway, fused, uncertainty
    )

    print("===== OVERTAKING RISK ANALYSIS =====")
    print("Risk:", result["risk"])
    print("Recommendation:", result["recommendation"])

    for reason in result["reasons"]:
        print("Warning:", reason)
