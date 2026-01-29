# Chemical Equipment Parameter Visualizer
### Hybrid Web + Desktop Application

A full-stack application for visualizing and analyzing chemical equipment data with both web (React) and desktop (PyQt5) interfaces, powered by a Django REST API backend.

## 📋 Project Overview

This application allows users to:
- Upload CSV files containing chemical equipment data
- View data summaries with statistics
- Visualize data through interactive charts
- Maintain history of last 5 uploads
- Generate PDF reports
- Access through both web browser and desktop application

## 🛠️ Tech Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework** - API
- **Pandas** - Data processing
- **ReportLab** - PDF generation
- **SQLite** - Database

### Web Frontend
- **React 18** - UI framework
- **Chart.js** - Data visualization
- **Axios** - HTTP client

### Desktop Frontend
- **PyQt5** - Desktop UI framework
- **Matplotlib** - Charts and graphs
- **Requests** - HTTP client

## 📁 Project Structure

```
chemical-equipment-visualizer/
├── backend/
│   ├── equipment_project/      # Django project settings
│   ├── api/                    # Django app for API
│   ├── manage.py
│   ├── requirements.txt
│   └── sample_equipment_data.csv
├── web-frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
├── desktop-frontend/
│   ├── main.py
│   └── requirements.txt
└── README.md
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn

### Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd chemical-equipment-visualizer
```

### Step 2: Setup Django Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional - for admin access)
python manage.py createsuperuser

# Start the development server
python manage.py runserver
```

The backend will run on `http://localhost:8000`

### Step 3: Setup React Web Frontend

Open a **new terminal** window:

```bash
# Navigate to web frontend directory
cd web-frontend

# Install dependencies
npm install

# Start the development server
npm start
```

The web app will open automatically at `http://localhost:3000`

### Step 4: Setup PyQt5 Desktop Application

Open a **new terminal** window:

```bash
# Navigate to desktop frontend directory
cd desktop-frontend

# Create virtual environment (if not using backend's venv)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the desktop application
python main.py
```

## 📊 CSV File Format

Your CSV file must have the following columns:

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Reactor-A1,Reactor,150.5,25.3,85.2
Heat Exchanger-B2,Heat Exchanger,200.8,30.5,120.5
Pump-C3,Pump,180.2,40.2,60.3
```

**Required Columns:**
- Equipment Name (string)
- Type (string)
- Flowrate (float)
- Pressure (float)
- Temperature (float)

A sample CSV file is provided in `backend/sample_equipment_data.csv`

## 🎯 Features

### 1. CSV Upload
- Upload equipment data via web or desktop interface
- Automatic validation of CSV format
- Real-time processing and storage

### 2. Data Visualization
- **Web**: Interactive charts using Chart.js
- **Desktop**: Static charts using Matplotlib
- Bar chart for average values
- Pie chart for equipment type distribution

### 3. Data Summary
- Total equipment count
- Average flowrate, pressure, and temperature
- Equipment type distribution
- Detailed data table

### 4. History Management
- Stores last 5 uploaded datasets
- Quick access to previous uploads
- View detailed information for any dataset

### 5. PDF Report Generation
- Comprehensive reports with:
  - Dataset summary
  - Equipment type distribution table
  - Detailed equipment data
- Downloadable from both interfaces

### 6. Authentication
- Basic authentication support
- Admin panel access at `/admin/`

## 🔌 API Endpoints

### Upload CSV
```
POST /api/upload/
Content-Type: multipart/form-data
Body: file=<csv-file>
```

### Get Summary
```
GET /api/summary/
Returns: List of last 5 datasets with summary
```

### Get Dataset Detail
```
GET /api/dataset/<dataset_id>/
Returns: Detailed dataset information with all items
```

### Generate PDF
```
GET /api/datasets/<dataset_id>/generate_pdf/
Returns: PDF file
```

## 🧪 Testing the Application

1. **Start all three servers** (backend, web frontend, desktop app)

2. **Upload the sample CSV:**
   - Use `backend/sample_equipment_data.csv`
   - Upload through either web or desktop interface

3. **Verify features:**
   - Check data summary statistics
   - View charts and visualizations
   - Browse equipment details table
   - Generate and download PDF report
   - Upload multiple files to test history

## 🎨 Screenshots

### Web Application
- Clean, modern interface
- Responsive design
- Interactive charts

### Desktop Application
- Native desktop experience
- Matplotlib visualizations
- Fast data access

## 🐛 Troubleshooting

### Backend Issues

**Port already in use:**
```bash
python manage.py runserver 8001
```

**Database errors:**
```bash
python manage.py migrate --run-syncdb
```

### Frontend Issues

**Module not found:**
```bash
npm install
# or
npm ci
```

**CORS errors:**
- Ensure backend is running on port 8000
- Check `settings.py` CORS configuration

### Desktop App Issues

**PyQt5 import error:**
```bash
pip install --upgrade PyQt5
```

**Connection refused:**
- Verify backend is running
- Check API_BASE_URL in `main.py`

## 📦 Building for Production

### Backend
```bash
python manage.py collectstatic
python manage.py check --deploy
```

### Web Frontend
```bash
npm run build
```

### Desktop Application
```bash
# Package with PyInstaller
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

## 🔐 Security Notes

- Change `SECRET_KEY` in `settings.py` for production
- Set `DEBUG = False` in production
- Configure proper CORS settings
- Use environment variables for sensitive data
- Implement proper authentication

## 📝 Future Enhancements

- User authentication and authorization
- Export data to Excel
- Advanced filtering and search
- Real-time data updates
- Multi-user collaboration
- Cloud deployment
- Data backup and restore

## 👥 Authors

Your Name - Intern Screening Task Submission

## 📄 License

This project is created for educational purposes as part of an internship screening task.

## 🙏 Acknowledgments

- Django documentation
- React documentation
- PyQt5 tutorials
- Chart.js library
- Matplotlib documentation

---

## 📬 Support

For issues or questions, please:
1. Check the troubleshooting section
2. Review the API documentation
3. Contact the maintainer

**Happy Coding! 🚀**
