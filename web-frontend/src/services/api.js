import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadCSV = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post(`${API_BASE_URL}/upload/`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  
  return response.data;
};

export const getSummary = async () => {
  const response = await api.get('/summary/');
  return response.data;
};

export const getDatasetDetail = async (datasetId) => {
  const response = await api.get(`/dataset/${datasetId}/`);
  return response.data;
};

export const downloadPDF = async (datasetId) => {
  const response = await axios.get(
    `${API_BASE_URL}/datasets/${datasetId}/generate_pdf/`,
    {
      responseType: 'blob',
    }
  );
  
  // Create download link
  const url = window.URL.createObjectURL(new Blob([response.data]));
  const link = document.createElement('a');
  link.href = url;
  link.setAttribute('download', `report_${datasetId}.pdf`);
  document.body.appendChild(link);
  link.click();
  link.remove();
};

export default api;
