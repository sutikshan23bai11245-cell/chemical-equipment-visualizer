import React from 'react';

const HistoryList = ({ datasets, onSelectDataset, selectedDatasetId }) => {
  if (!datasets || datasets.length === 0) {
    return (
      <div style={styles.container}>
        <h3 style={styles.title}>Upload History</h3>
        <p style={styles.noData}>No upload history yet</p>
      </div>
    );
  }

  return (
    <div style={styles.container}>
      <h3 style={styles.title}>Upload History (Last 5)</h3>
      <div style={styles.list}>
        {datasets.map((dataset) => (
          <div
            key={dataset.id}
            onClick={() => onSelectDataset(dataset.id)}
            style={{
              ...styles.item,
              backgroundColor: selectedDatasetId === dataset.id ? '#3498db' : 'white',
              color: selectedDatasetId === dataset.id ? 'white' : '#2c3e50',
            }}
          >
            <div style={styles.itemHeader}>
              <span style={styles.filename}>{dataset.filename}</span>
              <span style={styles.count}>{dataset.total_count} items</span>
            </div>
            <div style={styles.itemDate}>
              {new Date(dataset.upload_date).toLocaleString()}
            </div>
            <div style={styles.itemStats}>
              <span>Flowrate: {dataset.avg_flowrate?.toFixed(1)}</span>
              <span>Pressure: {dataset.avg_pressure?.toFixed(1)}</span>
              <span>Temp: {dataset.avg_temperature?.toFixed(1)}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

const styles = {
  container: {
    padding: '20px',
    maxWidth: '1200px',
    margin: '0 auto',
  },
  title: {
    color: '#2c3e50',
    marginBottom: '15px',
  },
  noData: {
    textAlign: 'center',
    padding: '30px',
    color: '#7f8c8d',
  },
  list: {
    display: 'flex',
    flexDirection: 'column',
    gap: '10px',
  },
  item: {
    padding: '15px',
    borderRadius: '8px',
    border: '2px solid #ecf0f1',
    cursor: 'pointer',
    transition: 'all 0.3s',
  },
  itemHeader: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '8px',
  },
  filename: {
    fontWeight: 'bold',
    fontSize: '16px',
  },
  count: {
    fontSize: '14px',
    opacity: 0.8,
  },
  itemDate: {
    fontSize: '13px',
    opacity: 0.7,
    marginBottom: '8px',
  },
  itemStats: {
    display: 'flex',
    gap: '15px',
    fontSize: '13px',
    opacity: 0.8,
  },
};

export default HistoryList;
