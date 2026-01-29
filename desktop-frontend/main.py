import sys
import requests
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QTableWidget, QTableWidgetItem,
    QMessageBox, QListWidget, QListWidgetItem, QSplitter, QTextEdit
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


API_BASE_URL = 'http://localhost:8000/api'


class UploadThread(QThread):
    """Thread for uploading CSV files"""
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)

    def __init__(self, filepath):
        super().__init__()
        self.filepath = filepath

    def run(self):
        try:
            with open(self.filepath, 'rb') as f:
                files = {'file': f}
                response = requests.post(f'{API_BASE_URL}/upload/', files=files)
                
                if response.status_code == 201:
                    self.finished.emit(response.json())
                else:
                    self.error.emit(f"Upload failed: {response.text}")
        except Exception as e:
            self.error.emit(str(e))


class ChartWidget(QWidget):
    """Widget for displaying matplotlib charts"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvas(self.figure)
        
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        self.setLayout(layout)
    
    def plot_averages(self, dataset):
        """Plot average parameter values"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        categories = ['Flowrate', 'Pressure', 'Temperature']
        values = [
            dataset.get('avg_flowrate', 0),
            dataset.get('avg_pressure', 0),
            dataset.get('avg_temperature', 0)
        ]
        colors = ['#3498db', '#e74c3c', '#f39c12']
        
        bars = ax.bar(categories, values, color=colors)
        ax.set_title('Average Parameter Values', fontsize=14, fontweight='bold')
        ax.set_ylabel('Values')
        ax.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom')
        
        self.canvas.draw()
    
    def plot_equipment_types(self, equipment_types):
        """Plot equipment type distribution"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        if not equipment_types:
            ax.text(0.5, 0.5, 'No data available', 
                   ha='center', va='center', fontsize=12)
            self.canvas.draw()
            return
        
        labels = list(equipment_types.keys())
        sizes = list(equipment_types.values())
        colors = plt.cm.Set3(range(len(labels)))
        
        ax.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
        ax.set_title('Equipment Type Distribution', fontsize=14, fontweight='bold')
        ax.axis('equal')
        
        self.canvas.draw()


class EquipmentVisualizerApp(QMainWindow):
    """Main desktop application window"""
    
    def __init__(self):
        super().__init__()
        self.current_dataset = None
        self.datasets = []
        self.init_ui()
        self.load_datasets()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle('Chemical Equipment Parameter Visualizer - Desktop')
        self.setGeometry(100, 100, 1400, 900)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Header
        header = QLabel('🧪 Chemical Equipment Parameter Visualizer')
        header.setFont(QFont('Arial', 18, QFont.Bold))
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet('background-color: #2c3e50; color: white; padding: 15px;')
        main_layout.addWidget(header)
        
        # Upload section
        upload_layout = QHBoxLayout()
        self.upload_btn = QPushButton('📁 Upload CSV File')
        self.upload_btn.clicked.connect(self.upload_csv)
        self.upload_btn.setStyleSheet('''
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        ''')
        
        self.pdf_btn = QPushButton('📄 Download PDF Report')
        self.pdf_btn.clicked.connect(self.download_pdf)
        self.pdf_btn.setStyleSheet('''
            QPushButton {
                background-color: #e74c3c;
                color: white;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        ''')
        self.pdf_btn.setEnabled(False)
        
        upload_layout.addWidget(self.upload_btn)
        upload_layout.addWidget(self.pdf_btn)
        upload_layout.addStretch()
        main_layout.addLayout(upload_layout)
        
        # Create splitter for history and content
        splitter = QSplitter(Qt.Horizontal)
        
        # Left panel - History
        history_widget = QWidget()
        history_layout = QVBoxLayout(history_widget)
        history_label = QLabel('Upload History (Last 5)')
        history_label.setFont(QFont('Arial', 12, QFont.Bold))
        history_layout.addWidget(history_label)
        
        self.history_list = QListWidget()
        self.history_list.itemClicked.connect(self.on_history_item_clicked)
        history_layout.addWidget(self.history_list)
        splitter.addWidget(history_widget)
        
        # Right panel - Content
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        
        # Summary section
        self.summary_text = QTextEdit()
        self.summary_text.setReadOnly(True)
        self.summary_text.setMaximumHeight(150)
        self.summary_text.setStyleSheet('background-color: #ecf0f1; padding: 10px;')
        content_layout.addWidget(self.summary_text)
        
        # Charts section
        charts_layout = QHBoxLayout()
        self.avg_chart = ChartWidget()
        self.type_chart = ChartWidget()
        charts_layout.addWidget(self.avg_chart)
        charts_layout.addWidget(self.type_chart)
        content_layout.addLayout(charts_layout)
        
        # Table section
        table_label = QLabel('Equipment Details')
        table_label.setFont(QFont('Arial', 12, QFont.Bold))
        content_layout.addWidget(table_label)
        
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature'])
        self.table.horizontalHeader().setStretchLastSection(True)
        content_layout.addWidget(self.table)
        
        splitter.addWidget(content_widget)
        splitter.setSizes([300, 1000])
        
        main_layout.addWidget(splitter)
        
        # Status bar
        self.statusBar().showMessage('Ready')
    
    def upload_csv(self):
        """Handle CSV file upload"""
        filepath, _ = QFileDialog.getOpenFileName(
            self, 'Select CSV File', '', 'CSV Files (*.csv)'
        )
        
        if filepath:
            self.statusBar().showMessage('Uploading...')
            self.upload_btn.setEnabled(False)
            
            self.upload_thread = UploadThread(filepath)
            self.upload_thread.finished.connect(self.on_upload_success)
            self.upload_thread.error.connect(self.on_upload_error)
            self.upload_thread.start()
    
    def on_upload_success(self, dataset):
        """Handle successful upload"""
        self.statusBar().showMessage('Upload successful!')
        self.upload_btn.setEnabled(True)
        self.load_datasets()
        self.display_dataset(dataset)
        QMessageBox.information(self, 'Success', 'CSV file uploaded successfully!')
    
    def on_upload_error(self, error_msg):
        """Handle upload error"""
        self.statusBar().showMessage('Upload failed')
        self.upload_btn.setEnabled(True)
        QMessageBox.critical(self, 'Error', f'Upload failed: {error_msg}')
    
    def load_datasets(self):
        """Load dataset history"""
        try:
            response = requests.get(f'{API_BASE_URL}/summary/')
            if response.status_code == 200:
                self.datasets = response.json()
                self.update_history_list()
                if self.datasets and not self.current_dataset:
                    self.load_dataset_detail(self.datasets[0]['id'])
        except Exception as e:
            self.statusBar().showMessage(f'Error loading datasets: {str(e)}')
    
    def update_history_list(self):
        """Update the history list widget"""
        self.history_list.clear()
        for dataset in self.datasets:
            item_text = f"{dataset['filename']} ({dataset['total_count']} items)"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, dataset['id'])
            self.history_list.addItem(item)
    
    def on_history_item_clicked(self, item):
        """Handle history item click"""
        dataset_id = item.data(Qt.UserRole)
        self.load_dataset_detail(dataset_id)
    
    def load_dataset_detail(self, dataset_id):
        """Load detailed dataset information"""
        try:
            response = requests.get(f'{API_BASE_URL}/dataset/{dataset_id}/')
            if response.status_code == 200:
                dataset = response.json()
                self.display_dataset(dataset)
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Error loading dataset: {str(e)}')
    
    def display_dataset(self, dataset):
        """Display dataset information"""
        self.current_dataset = dataset
        self.pdf_btn.setEnabled(True)
        
        # Update summary text
        summary = f"""
<h3>{dataset['filename']}</h3>
<p><b>Upload Date:</b> {dataset['upload_date']}</p>
<p><b>Total Equipment:</b> {dataset['total_count']}</p>
<p><b>Average Flowrate:</b> {dataset['avg_flowrate']:.2f}</p>
<p><b>Average Pressure:</b> {dataset['avg_pressure']:.2f}</p>
<p><b>Average Temperature:</b> {dataset['avg_temperature']:.2f}</p>
        """
        self.summary_text.setHtml(summary)
        
        # Update charts
        self.avg_chart.plot_averages(dataset)
        self.type_chart.plot_equipment_types(dataset.get('equipment_types', {}))
        
        # Update table
        items = dataset.get('items', [])
        self.table.setRowCount(len(items))
        
        for row, item in enumerate(items):
            self.table.setItem(row, 0, QTableWidgetItem(item['equipment_name']))
            self.table.setItem(row, 1, QTableWidgetItem(item['equipment_type']))
            self.table.setItem(row, 2, QTableWidgetItem(f"{item['flowrate']:.1f}"))
            self.table.setItem(row, 3, QTableWidgetItem(f"{item['pressure']:.1f}"))
            self.table.setItem(row, 4, QTableWidgetItem(f"{item['temperature']:.1f}"))
        
        self.table.resizeColumnsToContents()
        self.statusBar().showMessage(f'Loaded dataset: {dataset["filename"]}')
    
    def download_pdf(self):
        """Download PDF report"""
        if not self.current_dataset:
            return
        
        try:
            dataset_id = self.current_dataset['id']
            response = requests.get(
                f'{API_BASE_URL}/datasets/{dataset_id}/generate_pdf/',
                stream=True
            )
            
            if response.status_code == 200:
                filepath, _ = QFileDialog.getSaveFileName(
                    self, 'Save PDF Report', f"report_{dataset_id}.pdf", 'PDF Files (*.pdf)'
                )
                
                if filepath:
                    with open(filepath, 'wb') as f:
                        f.write(response.content)
                    QMessageBox.information(self, 'Success', 'PDF report saved successfully!')
            else:
                QMessageBox.critical(self, 'Error', 'Failed to generate PDF report')
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Error downloading PDF: {str(e)}')


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    window = EquipmentVisualizerApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
