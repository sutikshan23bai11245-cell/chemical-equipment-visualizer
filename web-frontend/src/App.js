import React, { useState, useEffect } from 'react';
import FileUpload from './components/FileUpload';
import DataSummary from './components/DataSummary';
import HistoryList from './components/HistoryList';
import { getSummary, getDatasetDetail, downloadPDF } from './services/api';

function App() {
  const [datasets, setDatasets] = useState([]);
  const [selectedDataset, setSelectedDataset] = useState(null);
  const [loading, setLoading] = useState(true);

  // Load datasets on mount
  useEffect(() => {
    loadDatasets();
  }, []);

  const loadDatasets = async () => {
    try {
      const data = await getSummary();
      setDatasets(data);
      if (data.length > 0) {
        loadDatasetDetail(data[0].id);
      }
    } catch (error) {
      console.error('Error loading datasets:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadDatasetDetail = async (datasetId) => {
    try {
      const data = await getDatasetDetail(datasetId);
      setSelectedDataset(data);
    } catch (error) {
      console.error('Error loading dataset detail:', error);
    }
  };

  const handleUploadSuccess = async (newDataset) => {
    await loadDatasets();
    setSelectedDataset(newDataset);
  };

  const handleSelectDataset = (datasetId) => {
    loadDatasetDetail(datasetId);
  };

  const handleDownloadPDF = async (datasetId) => {
    try {
      await downloadPDF(datasetId);
    } catch (error) {
      console.error('Error downloading PDF:', error);
      alert('Error downloading PDF report');
    }
  };

  return (
    <div style={styles.app}>
      <header style={styles.header}>
        <h1 style={styles.headerTitle}>🧪 Chemical Equipment Parameter Visualizer</h1>
        <p style={styles.headerSubtitle}>Web Application</p>
      </header>

      <main style={styles.main}>
        <FileUpload onUploadSuccess={handleUploadSuccess} />

        {loading ? (
          <div style={styles.loading}>Loading...</div>
        ) : (
          <>
            <HistoryList
              datasets={datasets}
              onSelectDataset={handleSelectDataset}
              selectedDatasetId={selectedDataset?.id}
            />

            <DataSummary
              dataset={selectedDataset}
              onDownloadPDF={handleDownloadPDF}
            />
          </>
        )}
      </main>

      <footer style={styles.footer}>
        <p>© 2026 Chemical Equipment Visualizer | Intern Screening Task</p>
      </footer>
    </div>
  );
}

const styles = {
  app: {
    minHeight: '100vh',
    backgroundColor: '#f5f6fa',
    fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
  },
  header: {
    backgroundColor: '#2c3e50',
    color: 'white',
    padding: '30px 20px',
    textAlign: 'center',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
  },
  headerTitle: {
    margin: '0 0 10px 0',
    fontSize: '32px',
  },
  headerSubtitle: {
    margin: 0,
    fontSize: '16px',
    opacity: 0.8,
  },
  main: {
    padding: '20px',
  },
  loading: {
    textAlign: 'center',
    padding: '50px',
    fontSize: '18px',
    color: '#7f8c8d',
  },
  footer: {
    backgroundColor: '#34495e',
    color: 'white',
    textAlign: 'center',
    padding: '20px',
    marginTop: '50px',
  },
};

export default App;
