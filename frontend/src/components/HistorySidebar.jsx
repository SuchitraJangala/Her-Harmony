import React from "react";
import "./../styles/HistorySidebar.css";

export default function HistorySidebar({ history }) {
  return (
    <div className="history-sidebar">
      <h3>History</h3>
      <ul>
        {history.map((item, index) => (
          <li key={index} className="history-item">
            <div>
              <strong>{item.condition}</strong>
              <span className="timestamp">
                {item.timestamp ? new Date(item.timestamp).toLocaleString() : ""}
              </span>
            </div>
            <span
              className={`risk-badge risk-${item.risk_level?.toLowerCase()}`}
            >
              {item.risk_level}
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}
