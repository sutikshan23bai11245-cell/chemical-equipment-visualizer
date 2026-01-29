import React, { useState } from 'react';
import { uploadCSV } from '../services/api';

const FileUpload = ({ onUploadSuccess }) => {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.name.endsWith('.csv')) {
      setFile(selectedFile);
      setError(null);
    } else {
      setFile(null);
      setError('Please select a valid CSV file');
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file first');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const data = await uploadCSV(file);
      onUploadSuccess(data);
      setFile(null);
      // Reset file input
      document.getElementById('file-input').value = '';
    } catch (err) {
      setError(err.response?.data?.error || 'Error uploading file');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.title}>Upload Equipment Data CSV</h2>
      
      <div style={styles.uploadBox}>
        <input
          id="file-input"
          type="file"
          accept=".csv"
          onChange={handleFileChange}
          style={styles.fileInput}
        />
        
        {file && (
          <p style={styles.fileName}>Selected: {file.name}</p>
        )}
        
        <button
          onClick={handleUpload}
          disabled={!file || loading}
          style={{
            ...styles.button,
            opacity: (!file || loading) ? 0.5 : 1,
            cursor: (!file || loading) ? 'not-allowed' : 'pointer',
          }}
        >
          {loading ? 'Uploading...' : 'Upload CSV'}
        </button>
        
        {error && (
          <p style={styles.error}>{error}</p>
        )}
      </div>

      <div style={styles.instructions}>
        <h3>CSV Format Requirements:</h3>
        <ul>
          <li>Columns: Equipment Name, Type, Flowrate, Pressure, Temperature</li>
          <li>All columns must be present</li>
          <li>Numeric values for Flowrate, Pressure, and Temperature</li>
        </ul>
      </div>
    </div>
  );
};

const styles = {
  container: {
    padding: '20px',
    maxWidth: '800px',
    margin: '0 auto',
  },
  title: {
    color: '#2c3e50',
    marginBottom: '20px',
  },
  uploadBox: {
    border: '2px dashed #3498db',
    borderRadius: '8px',
    padding: '30px',
    textAlign: 'center',
    backgroundColor: '#f8f9fa',
  },
  fileInput: {
    marginBottom: '15px',
    padding: '10px',
    width: '100%',
    maxWidth: '400px',
  },
  fileName: {
    color: '#27ae60',
    fontWeight: 'bold',
    marginBottom: '15px',
  },
  button: {
    backgroundColor: '#3498db',
    color: 'white',
    padding: '12px 30px',
    border: 'none',
    borderRadius: '5px',
    fontSize: '16px',
    fontWeight: 'bold',
    transition: 'background-color 0.3s',
  },
  error: {
    color: '#e74c3c',
    marginTop: '15px',
    fontWeight: 'bold',
  },
  instructions: {
    marginTop: '30px',
    padding: '20px',
    backgroundColor: '#ecf0f1',
    borderRadius: '8px',
  },
};

export default FileUpload;
