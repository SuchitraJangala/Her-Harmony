import React, { useState } from "react";
import Chatbot from "./components/Chatbot.jsx";
import HistorySidebar from "./components/HistorySidebar.jsx";
import Recommendations from "./components/Recommendations.jsx";
import "./styles/App.css";

export default function App() {
  const [condition, setCondition] = useState("");
  const [risk, setRisk] = useState("");
  const [recommendations, setRecommendations] = useState({});
  const [history, setHistory] = useState([]);

  return (
    <div className="app-container">
      <HistorySidebar history={history} />
      <div className="main-content">
        <Chatbot
          setCondition={setCondition}
          setRisk={setRisk}
          setRecommendations={setRecommendations}
          setHistory={setHistory}
        />
        <Recommendations
          condition={condition}
          risk={risk}
          recommendations={recommendations}
        />
      </div>
    </div>
  );
}
