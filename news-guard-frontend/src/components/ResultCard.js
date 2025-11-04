import React from 'react';

export default function ResultCard({ result }) {
  if (!result) return null;
  if (result.verdict === 'ERROR') {
    return <div style={{color:'red', marginTop:20}}>Error: {result.message}</div>;
  }

  const verdict = result.verdict?.toUpperCase();
  const isFake = verdict === 'FAKE';
  const color = isFake ? '#d32f2f' : '#2e7d32';

  return (
    <div style={{
      background: 'white',
      borderRadius: 12,
      boxShadow: '0 2px 6px rgba(0,0,0,0.08)',
      padding: 20,
      maxWidth: 700,
      width: '100%',
      marginTop: 10,
      textAlign: 'center'
    }}>
      <h2 style={{color}}>{verdict}</h2>
      <p style={{margin: '8px 0', color:'#555'}}>
        Confidence: {(result.confidence * 100).toFixed(1)}%
      </p>
      {isFake && result.attribution && (
        <p style={{margin: '8px 0', color:'#333'}}>
          Source: <strong>{result.attribution}</strong>
          {result.attr_confidence && (
            <span style={{color:'#777'}}> ({(result.attr_confidence * 100).toFixed(1)}%)</span>
          )}
        </p>
      )}
    </div>
  );
}
