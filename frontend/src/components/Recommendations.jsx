import React from "react";
import "./../styles/Recommendations.css";

export default function Recommendations({ condition, risk, recommendations }) {
  if (!condition) return null;

  return (
    <div className="recommendations-container">
      <h3>Recommendations for {condition} ({risk} risk)</h3>
      <div className="recommendation-cards">
        {recommendations.diet && (
          <div className="card diet-card">
            <h4>Diet</h4>
            <p>{recommendations.diet}</p>
          </div>
        )}
        {recommendations.yoga && (
          <div className="card yoga-card">
            <h4>Yoga</h4>
            <p>{recommendations.yoga}</p>
          </div>
        )}
        {recommendations.medication && (
          <div className="card medication-card">
            <h4>Medication</h4>
            <p>{recommendations.medication}</p>
          </div>
        )}
      </div>
    </div>
  );
}
