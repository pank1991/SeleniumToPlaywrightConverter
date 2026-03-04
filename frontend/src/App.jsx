import { useState } from 'react'
import './App.css'

function App() {
  const [sourceCode, setSourceCode] = useState('// Paste your Selenium Java TestNG code here\n');
  const [languageTarget, setLanguageTarget] = useState('javascript');
  const [filename, setFilename] = useState('MyConvertedTest');
  
  const [status, setStatus] = useState('idle');
  const [convertedCode, setConvertedCode] = useState('');
  const [outputFileLocation, setOutputFileLocation] = useState('');
  const [errorMessage, setErrorMessage] = useState('');

  const handleConvert = async () => {
    setStatus('converting');
    setErrorMessage('');
    setConvertedCode('');
    setOutputFileLocation('');

    try {
      const response = await fetch('http://localhost:8000/convert', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          source_code: sourceCode,
          language_target: languageTarget,
          filename: filename
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || data.error_message || 'Conversion failed');
      }

      setConvertedCode(data.converted_code || '');
      setOutputFileLocation(data.output_file || '');
      setStatus('success');
      
    } catch (error) {
      setErrorMessage(error.message);
      setStatus('error');
    }
  };

  return (
    <div className="container">
      <header className="header">
        <h1>🚀 Selenium to Playwright Converter</h1>
        <p>A deterministic translation engine using CodeLlama</p>
      </header>
      
      <main className="main-content">
        <section className="input-panel panel">
          <div className="panel-header">
            <h2>Source: Selenium Java</h2>
            <div className="controls">
              <label>Filename:</label>
              <input 
                type="text" 
                value={filename} 
                onChange={(e) => setFilename(e.target.value)}
                placeholder="MyTest"
              />
              <label>Target:</label>
              <select value={languageTarget} onChange={(e) => setLanguageTarget(e.target.value)}>
                <option value="javascript">JavaScript</option>
                <option value="typescript">TypeScript</option>
              </select>
            </div>
          </div>
          <textarea
            className="code-editor"
            value={sourceCode}
            onChange={(e) => setSourceCode(e.target.value)}
            spellCheck={false}
          />
          <button 
            className={`convert-btn ${status === 'converting' ? 'loading' : ''}`}
            onClick={handleConvert}
            disabled={status === 'converting'}
          >
            {status === 'converting' ? 'Converting...' : '⚡ Convert Code'}
          </button>
        </section>

        <section className="output-panel panel">
          <div className="panel-header">
            <h2>Output: Playwright {languageTarget === 'javascript' ? 'JS' : 'TS'}</h2>
            {status === 'success' && <span className="status-badge success">Success</span>}
            {status === 'error' && <span className="status-badge error">Error</span>}
          </div>
          
          {status === 'error' ? (
            <div className="error-box">
              🚨 <strong>Error:</strong> {errorMessage}
            </div>
          ) : (
             <textarea
               className="code-editor"
               readOnly
               value={convertedCode || '// Converted output will appear here'}
             />
          )}

          {outputFileLocation && (
             <div className="location-info">
               💾 <strong>Saved to:</strong> {outputFileLocation}
             </div>
          )}
        </section>
      </main>
    </div>
  )
}

export default App
