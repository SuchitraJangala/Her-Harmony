import React from "react";
import "./../styles/InputForm.css";

export default function InputForm({ answers, setAnswers }) {
  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setAnswers({
      ...answers,
      [name]: type === "checkbox" ? checked : value
    });
  };

  return (
    <div className="form-container">
      <h2>Menstrual Health Assessment</h2>

      {/* Symptoms Section */}
      <div className="form-section">
        <h3>Symptoms</h3>
        <div className="checkbox-group">
          <label><input type="checkbox" name="severe_pain" onChange={handleChange}/> Severe cramps</label>
          <label><input type="checkbox" name="heavy_bleeding" onChange={handleChange}/> Heavy bleeding</label>
          <label><input type="checkbox" name="mood_swings" onChange={handleChange}/> Mood swings / irritability</label>
          <label><input type="checkbox" name="fatigue" onChange={handleChange}/> Fatigue / low energy</label>
          <label><input type="checkbox" name="migraines" onChange={handleChange}/> Headaches / migraines</label>
          <label><input type="checkbox" name="irregular_cycles" onChange={handleChange}/> Irregular cycles</label>
          <label><input type="checkbox" name="ovulation_pain" onChange={handleChange}/> Ovulation pain</label>
          <label><input type="checkbox" name="bloating" onChange={handleChange}/> Bloating</label>
          <label><input type="checkbox" name="breast_tenderness" onChange={handleChange}/> Breast tenderness</label>
          <label><input type="checkbox" name="pelvic_pressure" onChange={handleChange}/> Pelvic pressure / discomfort</label>
          <label><input type="checkbox" name="weight_gain" onChange={handleChange}/> Weight gain</label>
          <label><input type="checkbox" name="low_weight" onChange={handleChange}/> Low weight / underweight</label>
        </div>
      </div>

      {/* Lifestyle Section */}
      <div className="form-section">
        <h3>Lifestyle</h3>
        <div className="input-group">
          <label>Age: <input type="number" name="age" onChange={handleChange}/></label>
          <label>Weight (kg): <input type="number" name="weight" onChange={handleChange}/></label>
          <label>Sleep per night (hours): <input type="number" name="sleep_hours" onChange={handleChange}/></label>
        </div>
      </div>
    </div>
  );
}
