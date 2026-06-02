import { useState } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post(
        "http://127.0.0.1:5000/predict",
        formData
      );

      setResult(
        `${res.data.prediction} (${(res.data.confidence * 100).toFixed(2)}%)`
      );
    } catch (err) {
      setResult("Erro ao prever imagem");
    }
  };

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>Classificador CNN 🚀</h1>

      <input type="file" onChange={handleFileChange} />

      <br /><br />

      <button onClick={handleUpload}>
        Prever imagem
      </button>

      <h2>{result}</h2>
    </div>
  );
}

export default App;