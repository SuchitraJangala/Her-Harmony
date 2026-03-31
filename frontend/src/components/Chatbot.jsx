import React, { useState } from "react";
import InputForm from "./InputForm.jsx";
import { predictCondition } from "../api/api.js";
import "./../styles/Chatbot.css";

export default function Chatbot({ setCondition, setRisk, setRecommendations, setHistory }) {
  const [answers, setAnswers] = useState({});
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    const result = await predictCondition(answers);
    setCondition(result.condition);
    setRisk(result.risk_level);
    setRecommendations(result.recommendations);
    setHistory(prev => [...prev, result]);
    setLoading(false);
  };

  return (
    <div className="chatbot-container">
      <h2 className="chatbot-header">
        <img src="/favicon.ico" alt="Chatbot Icon" className="chatbot-icon"/>
        Menstrual Cycle Assist Chatbot
      </h2>
      <InputForm answers={answers} setAnswers={setAnswers} />
      <button className="submit-btn" onClick={handleSubmit} disabled={loading}>
        {loading ? "Analyzing..." : "Submit"}
      </button>
    </div>
  );
}
