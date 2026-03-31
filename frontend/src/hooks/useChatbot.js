import { useState } from "react";

export default function useChatbot() {
  const [answers, setAnswers] = useState({});
  const [condition, setCondition] = useState("");
  const [risk, setRisk] = useState("");
  const [recommendations, setRecommendations] = useState({});
  const [history, setHistory] = useState([]);

  return {
    answers, setAnswers,
    condition, setCondition,
    risk, setRisk,
    recommendations, setRecommendations,
    history, setHistory
  };
}
