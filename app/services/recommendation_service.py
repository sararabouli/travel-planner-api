def calculate_travel_recommendation(temperature: float, conditions: str) -> dict:
    score = 10
    conditions_lower = conditions.lower()

    if 18 <= temperature <= 26:
        score -= 0
    elif 10 <= temperature < 18 or 26 < temperature <= 32:
        score -= 2
    else:
        score -= 4

    bad_weather_keywords = [
        "pluie",
        "orage",
        "neige",
        "tempête",
        "averse",
    ]

    medium_weather_keywords = [
        "nuageux",
        "couvert",
        "brouillard",
    ]

    if any(keyword in conditions_lower for keyword in bad_weather_keywords):
        score -= 3
    elif any(keyword in conditions_lower for keyword in medium_weather_keywords):
        score -= 1

    score = max(1, min(score, 10))

    if score >= 8:
        recommendation = "Très bonnes conditions pour visiter la ville."
    elif score >= 6:
        recommendation = "Conditions correctes pour visiter la ville."
    elif score >= 4:
        recommendation = "Conditions moyennes, prévoyez quelques adaptations."
    else:
        recommendation = "Conditions peu favorables pour visiter la ville aujourd’hui."

    return {
        "travel_score": score,
        "recommendation": recommendation,
    }