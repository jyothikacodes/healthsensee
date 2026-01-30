import { useState, useEffect } from "react";
import { fetchSymptoms, predictDisease } from "../api";

export default function SymptomForm() {
  const [symptomsList, setSymptomsList] = useState([]);
  const [selectedSymptoms, setSelectedSymptoms] = useState([]);
  const [result, setResult] = useState(null);

  useEffect(() => {
    async function loadSymptoms() {
      const data = await fetchSymptoms();
      setSymptomsList(data.symptoms);
    }
    loadSymptoms();
  }, []);

  const toggleSymptom = (symptom) => {
    setSelectedSymptoms(prev =>
      prev.includes(symptom)
        ? prev.filter(s => s !== symptom)
        : [...prev, symptom]
    );
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const data = await predictDisease(selectedSymptoms);
    setResult(data);
  };

  return (
    <div className="p-4">
      <h2 className="text-xl font-bold mb-2">Enter Your Symptoms</h2>
      <form onSubmit={handleSubmit}>
        {symptomsList.map(symptom => (
          <div key={symptom}>
            <label>
              <input
                type="checkbox"
                value={symptom}
                checked={selectedSymptoms.includes(symptom)}
                onChange={() => toggleSymptom(symptom)}
              />
              {symptom}
            </label>
          </div>
        ))}
        <button type="submit" className="mt-2 px-4 py-2 bg-blue-500 text-white rounded">
          Predict Disease
        </button>
      </form>

      {result && (
        <div className="mt-4 p-4 border rounded bg-gray-100">
          <h3 className="text-lg font-bold">Disease Predicted: {result.disease}</h3>
          <p>{result.explanation}</p>
        </div>
      )}
    </div>
  );
}
