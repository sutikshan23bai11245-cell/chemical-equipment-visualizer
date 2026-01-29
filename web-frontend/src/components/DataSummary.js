import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js';
import { Bar, Pie } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
);

const DataSummary = ({ dataset, onDownloadPDF }) => {
  if (!dataset) {
    return <div style={styles.noData}>No data available. Please upload a CSV file.</div>;
  }

  // Prepare data for average values chart
  const avgData = {
    labels: ['Flowrate', 'Pressure', 'Temperature'],
    datasets: [
      {
        label: 'Average Values',
        data: [
          dataset.avg_flowrate,
          dataset.avg_pressure,
          dataset.avg_temperature,
        ],
        backgroundColor: [
          'rgba(54, 162, 235, 0.6)',
          'rgba(255, 99, 132, 0.6)',
          'rgba(255, 206, 86, 0.6)',
        ],
        borderColor: [
          'rgba(54, 162, 235, 1)',
          'rgba(255, 99, 132, 1)',
          'rgba(255, 206, 86, 1)',
        ],
        borderWidth: 1,
      },
    ],
  };

  // Prepare data for equipment type distribution
  const typeLabels = Object.keys(dataset.equipment_types || {});
  const typeCounts = Object.values(dataset.equipment_types || {});

  const typeData = {
    labels: typeLabels,
    datasets: [
      {
        label: 'Equipment Count',
        data: typeCounts,
        backgroundColor: [
          'rgba(255, 99, 132, 0.6)',
          'rgba(54, 162, 235, 0.6)',
          'rgba(255, 206, 86, 0.6)',
          'rgba(75, 192, 192, 0.6)',
          'rgba(153, 102, 255, 0.6)',
        ],
        borderColor: [
          'rgba(255, 99, 132, 1)',
          'rgba(54, 162, 235, 1)',
          'rgba(255, 206, 86, 1)',
          'rgba(75, 192, 192, 1)',
          'rgba(153, 102, 255, 1)',
        ],
        borderWidth: 1,
      },
    ],
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: {
        position: 'top',
      },
    },
  };

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <h2 style={styles.title}>Dataset Summary: {dataset.filename}</h2>
        <button onClick={() => onDownloadPDF(dataset.id)} style={styles.pdfButton}>
          Download PDF Report
        </button>
      </div>

      <div style={styles.statsGrid}>
        <div style={styles.statCard}>
          <h3>Total Equipment</h3>
          <p style={styles.statValue}>{dataset.total_count}</p>
        </div>
        <div style={styles.statCard}>
          <h3>Avg Flowrate</h3>
          <p style={styles.statValue}>{dataset.avg_flowrate?.toFixed(2)}</p>
        </div>
        <div style={styles.statCard}>
          <h3>Avg Pressure</h3>
          <p style={styles.statValue}>{dataset.avg_pressure?.toFixed(2)}</p>
        </div>
        <div style={styles.statCard}>
          <h3>Avg Temperature</h3>
          <p style={styles.statValue}>{dataset.avg_temperature?.toFixed(2)}</p>
        </div>
      </div>

      <div style={styles.chartsContainer}>
        <div style={styles.chartBox}>
          <h3 style={styles.chartTitle}>Average Parameter Values</h3>
          <Bar data={avgData} options={chartOptions} />
        </div>

        <div style={styles.chartBox}>
          <h3 style={styles.chartTitle}>Equipment Type Distribution</h3>
          <Pie data={typeData} options={chartOptions} />
        </div>
      </div>

      {dataset.items && dataset.items.length > 0 && (
        <div style={styles.tableContainer}>
          <h3 style={styles.tableTitle}>Equipment Details</h3>
          <table style={styles.table}>
            <thead>
              <tr style={styles.tableHeader}>
                <th style={styles.th}>Equipment Name</th>
                <th style={styles.th}>Type</th>
                <th style={styles.th}>Flowrate</th>
                <th style={styles.th}>Pressure</th>
                <th style={styles.th}>Temperature</th>
              </tr>
            </thead>
            <tbody>
              {dataset.items.slice(0, 10).map((item, index) => (
                <tr key={item.id} style={index % 2 === 0 ? styles.tableRowEven : styles.tableRowOdd}>
                  <td style={styles.td}>{item.equipment_name}</td>
                  <td style={styles.td}>{item.equipment_type}</td>
                  <td style={styles.td}>{item.flowrate.toFixed(1)}</td>
                  <td style={styles.td}>{item.pressure.toFixed(1)}</td>
                  <td style={styles.td}>{item.temperature.toFixed(1)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {dataset.items.length > 10 && (
            <p style={styles.tableNote}>Showing first 10 of {dataset.items.length} items</p>
          )}
        </div>
      )}
    </div>
  );
};

const styles = {
  container: {
    padding: '20px',
    maxWidth: '1200px',
    margin: '0 auto',
  },
  header: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '30px',
  },
  title: {
    color: '#2c3e50',
    margin: 0,
  },
  pdfButton: {
    backgroundColor: '#e74c3c',
    color: 'white',
    padding: '10px 20px',
    border: 'none',
    borderRadius: '5px',
    cursor: 'pointer',
    fontWeight: 'bold',
  },
  noData: {
    textAlign: 'center',
    padding: '50px',
    color: '#7f8c8d',
    fontSize: '18px',
  },
  statsGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
    gap: '20px',
    marginBottom: '30px',
  },
  statCard: {
    backgroundColor: '#ecf0f1',
    padding: '20px',
    borderRadius: '8px',
    textAlign: 'center',
  },
  statValue: {
    fontSize: '32px',
    fontWeight: 'bold',
    color: '#3498db',
    margin: '10px 0 0 0',
  },
  chartsContainer: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(400px, 1fr))',
    gap: '30px',
    marginBottom: '30px',
  },
  chartBox: {
    backgroundColor: 'white',
    padding: '20px',
    borderRadius: '8px',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
  },
  chartTitle: {
    color: '#2c3e50',
    marginBottom: '15px',
    textAlign: 'center',
  },
  tableContainer: {
    backgroundColor: 'white',
    padding: '20px',
    borderRadius: '8px',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
    overflowX: 'auto',
  },
  tableTitle: {
    color: '#2c3e50',
    marginBottom: '15px',
  },
  table: {
    width: '100%',
    borderCollapse: 'collapse',
  },
  tableHeader: {
    backgroundColor: '#34495e',
    color: 'white',
  },
  th: {
    padding: '12px',
    textAlign: 'left',
    fontWeight: 'bold',
  },
  td: {
    padding: '10px',
    borderBottom: '1px solid #ecf0f1',
  },
  tableRowEven: {
    backgroundColor: '#f8f9fa',
  },
  tableRowOdd: {
    backgroundColor: 'white',
  },
  tableNote: {
    marginTop: '10px',
    color: '#7f8c8d',
    fontStyle: 'italic',
  },
};

export default DataSummary;
