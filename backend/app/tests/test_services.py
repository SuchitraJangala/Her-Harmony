from app.services.risk_assessment import assess_risk

def test_assess_risk():
    cond, risk = assess_risk({"severe_pain": True})
    assert cond == "Dysmenorrhea"
    assert risk == "High"
