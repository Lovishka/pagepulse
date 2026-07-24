import { useState } from "react";
import API from "./api";
import axios from "axios";
import "./index.css";

function App() {
  const [url, setUrl] = useState("");
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAudit = async () => {
    if (!url) {
      setError("Please enter a URL.");
      return;
    }

    setLoading(true);
    setError("");
    setReport(null);

    try {
      const response = await API.post("/audit", {
  url: url,
});

      setReport(response.data);

    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Something went wrong."
      );
    }

    setLoading(false);
  };

  return (
    <div className="container">

      <h1>Page Pulse</h1>

      <input
        type="text"
        placeholder="https://example.com"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />

      <button onClick={handleAudit}>
        Audit
      </button>

      {loading && <p>Loading...</p>}

      {error && (
        <p className="error">{error}</p>
      )}

      {report && (
  <div className="card">
    <h2>Audit Report</h2>

    <div className="report-grid">

      <div className="item">
        <h3>HTTP Status</h3>
        <p>{report.status}</p>
      </div>

      <div className="item">
        <h3>Response Time</h3>
        <p>{report.response_time_ms} ms</p>
      </div>

      <div className="item">
        <h3>Title</h3>
        <p>{report.title || "Not Found"}</p>
      </div>

      <div className="item">
        <h3>Meta Description</h3>
        <p>{report.meta_description || "Not Found"}</p>
      </div>

      <div className="item">
        <h3>H1 Count</h3>
        <p>{report.h1_count}</p>
      </div>

      <div className="item">
        <h3>Images Missing Alt</h3>
        <p>{report.images_missing_alt}</p>
      </div>

      <div className="item">
        <h3>Word Count</h3>
        <p>{report.word_count}</p>
      </div>

    </div>
  </div>
)}

      <footer>
  Built for{" "}
  <a
    href="https://digitalheroesco.com"
    target="_blank"
    rel="noreferrer"
  >
    Digital Heroes Training Task
  </a>
</footer>

    </div>
  );
}

export default App;