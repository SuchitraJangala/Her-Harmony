def assess_risk(user_input):
    # Rule-based scoring for conditions
    if user_input.get("severe_pain"):
        return "Dysmenorrhea", "High"
    if user_input.get("heavy_bleeding"):
        return "Menorrhagia", "Medium"
    if user_input.get("irregular_cycles") and user_input.get("fatigue"):
        return "Oligomenorrhea", "Medium"
    if user_input.get("migraines"):
        return "Menstrual Migraines", "Medium"
    if user_input.get("ovulation_pain"):
        return "Ovulation Pain", "Low"
    if user_input.get("irregular_cycles") and user_input.get("weight_gain"):
        return "PCOS/PCOD", "Medium"
    if user_input.get("severe_pain") and user_input.get("bloating"):
        return "Endometriosis", "High"
    if user_input.get("heavy_bleeding") and user_input.get("pelvic_pressure"):
        return "Uterine Fibroids", "Medium"
    if user_input.get("heavy_bleeding") and user_input.get("fatigue") and user_input.get("low_weight"):
        return "Iron Deficiency Anemia", "High"
    if user_input.get("mood_swings") or user_input.get("fatigue"):
        return "Premenstrual Syndrome", "Low"
    return "Normal Cycle", "Low"
