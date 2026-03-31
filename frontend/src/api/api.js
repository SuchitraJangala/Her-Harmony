// ✅ No need for BASE_URL now, proxy handles it
export async function predictCondition(answers) {
  const res = await fetch(`/api/chatbot/predict`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ answers }),
  });
  return res.json();
}

export async function getHistory() {
  const res = await fetch(`/api/history/`);
  return res.json();
}

export async function getRecommendations() {
  const res = await fetch(`/api/health/recommendations`);
  return res.json();
}
