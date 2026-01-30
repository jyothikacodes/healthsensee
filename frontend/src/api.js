export async function fetchSymptoms() {
  const response = await fetch("http://localhost:8000/symptoms");
  return response.json();
}

export async function predictDisease(symptoms) {
  const response = await fetch("http://localhost:8000/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ symptoms }),
  });
  return response.json();
}
