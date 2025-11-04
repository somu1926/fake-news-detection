import React, { useState } from 'react';
import ResultCard from './components/ResultCard';
import './App.css';

function App() {
  const [title, setTitle] = useState('');
  const [body, setBody] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyze = async () => {
    if (!title && !body) return;
    setLoading(true);
    setResult(null);
    try {
      const res = await fetch('http://127.0.0.1:8000/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title, body })
      });
      const data = await res.json();
      setResult(data);
    } catch (err) {
      setResult({ verdict: 'ERROR', message: err.toString() });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>NewsGuard</h1>
        <p>AI-powered Fake News Detection System</p>
      </header>

      <main className="main-content">
        <div className="input-card">
          <input
            className="title-input"
            placeholder="Enter news title (optional)"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
          />
          <textarea
            className="body-input"
            rows="8"
            placeholder="Paste or type the news content here..."
            value={body}
            onChange={(e) => setBody(e.target.value)}
          />
          <button className="analyze-btn" onClick={analyze} disabled={loading}>
            {loading ? 'Analyzing...' : 'Analyze News'}
          </button>
        </div>

        <ResultCard result={result} />
      </main>

     
    </div>
  );
}

export default App;
