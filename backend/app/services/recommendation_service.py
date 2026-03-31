def get_general_recommendations(condition):
    if condition == "Dysmenorrhea":
        return {
            "diet": "Magnesium-rich foods (leafy greens, nuts). Stay hydrated.",
            "yoga": "Child’s Pose, Cat-Cow, gentle stretching.",
            "medication": "NSAIDs like ibuprofen if pain is severe."
        }
    elif condition == "Premenstrual Syndrome":
        return {
            "diet": "Whole grains, fruits, omega-3 rich foods.",
            "yoga": "Breathing exercises, meditation, gentle yoga flow.",
            "medication": "Lifestyle changes; SSRIs or hormonal therapy if severe."
        }
    elif condition == "Menorrhagia":
        return {
            "diet": "Iron-rich foods (spinach, beans, red meat). Vitamin C for absorption.",
            "yoga": "Legs-up-the-wall pose, restorative yoga.",
            "medication": "Consult doctor for hormonal therapy or iron supplements."
        }
    elif condition == "Oligomenorrhea":
        return {
            "diet": "Balanced diet, avoid processed foods.",
            "yoga": "Sun Salutations, Butterfly Pose.",
            "medication": "Consult gynecologist for cycle regulation."
        }
    elif condition == "Menstrual Migraines":
        return {
            "diet": "Hydration, magnesium-rich foods, avoid caffeine.",
            "yoga": "Restorative yoga, breathing exercises.",
            "medication": "Pain relief medication; consult doctor if frequent."
        }
    elif condition == "Ovulation Pain":
        return {
            "diet": "Anti-inflammatory foods (berries, turmeric).",
            "yoga": "Gentle stretching, relaxation poses.",
            "medication": "Pain relief if severe."
        }
    elif condition == "PCOS/PCOD":
        return {
            "diet": "Low glycemic foods, avoid processed sugar.",
            "yoga": "Sun Salutations, Butterfly Pose.",
            "medication": "Consult gynecologist for hormonal regulation."
        }
    elif condition == "Endometriosis":
        return {
            "diet": "Anti-inflammatory diet (omega-3, leafy greens).",
            "yoga": "Gentle yoga, relaxation, breathing exercises.",
            "medication": "Consult gynecologist for pain management."
        }
    elif condition == "Uterine Fibroids":
        return {
            "diet": "Iron-rich foods, avoid red meat.",
            "yoga": "Restorative yoga, gentle stretching.",
            "medication": "Consult doctor for treatment options."
        }
    elif condition == "Iron Deficiency Anemia":
        return {
            "diet": "Iron-rich foods, vitamin C for absorption.",
            "yoga": "Gentle yoga, avoid strenuous exercise.",
            "medication": "Iron supplements; consult doctor."
        }
    else:
        return {
            "diet": "Balanced diet with fruits, vegetables, and whole grains.",
            "yoga": "Gentle yoga and relaxation.",
            "medication": "No medication needed."
        }
