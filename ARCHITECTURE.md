# 🏗️ PROJECT ARCHITECTURE

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                   USER INTERFACES                            │
├──────────────────────────┬──────────────────────────────────┤
│   WEB FRONTEND           │   DESKTOP FRONTEND               │
│   (React + Chart.js)     │   (PyQt5 + Matplotlib)          │
│   Port: 3000             │   Standalone App                 │
└──────────────┬───────────┴──────────────┬───────────────────┘
               │                          │
               │    HTTP Requests         │
               │                          │
               ▼                          ▼
        ┌─────────────────────────────────────────┐
        │     DJANGO REST API BACKEND             │
        │     Port: 8000                          │
        │                                         │
        │  Endpoints:                             │
        │  - POST /api/upload/                   │
        │  - GET  /api/summary/                  │
        │  - GET  /api/dataset/<id>/             │
        │  - GET  /api/datasets/<id>/pdf/        │
        └──────────────┬──────────────────────────┘
                       │
                       ▼
        ┌─────────────────────────────────────────┐
        │     SQLITE DATABASE                      │
        │                                          │
        │  Tables:                                 │
        │  - api_equipmentdataset                 │
        │  - api_equipmentitem                    │
        │  - auth_user                            │
        └──────────────────────────────────────────┘
```

---

## Data Flow

### 1. CSV Upload Flow

```
User selects CSV file
        │
        ▼
Frontend validates extension (.csv)
        │
        ▼
POST request to /api/upload/
        │
        ▼
Backend receives file
        │
        ▼
Pandas reads and validates CSV
        │
        ▼
Calculate statistics (avg, count, etc.)
        │
        ▼
Save to database:
  - EquipmentDataset (summary)
  - EquipmentItem (details)
        │
        ▼
Keep only last 5 datasets
        │
        ▼
Return JSON response with data
        │
        ▼
Frontend displays:
  - Statistics cards
  - Charts (Bar, Pie)
  - Data table
```

### 2. View History Flow

```
User clicks history item
        │
        ▼
GET request to /api/dataset/<id>/
        │
        ▼
Backend queries database
        │
        ▼
Returns dataset with all items
        │
        ▼
Frontend updates:
  - Summary section
  - Charts
  - Data table
```

### 3. PDF Generation Flow

```
User clicks "Download PDF"
        │
        ▼
GET request to /api/datasets/<id>/generate_pdf/
        │
        ▼
Backend uses ReportLab
        │
        ▼
Creates PDF with:
  - Summary stats
  - Type distribution table
  - Equipment details table
        │
        ▼
Returns PDF file
        │
        ▼
Frontend/Desktop saves to disk
```

---

## Technology Stack Details

### Backend (Django)
```
Django Framework
    ├── Django REST Framework (API)
    ├── CORS Headers (Cross-origin requests)
    ├── Pandas (CSV processing)
    ├── ReportLab (PDF generation)
    └── SQLite (Database)

File Structure:
backend/
├── equipment_project/
│   ├── settings.py      # Configuration
│   ├── urls.py          # URL routing
│   └── wsgi.py          # Server gateway
├── api/
│   ├── models.py        # Database models
│   ├── views.py         # Request handlers
│   ├── serializers.py   # Data serialization
│   ├── urls.py          # API routes
│   └── admin.py         # Admin interface
└── manage.py            # Django CLI
```

### Web Frontend (React)
```
React
    ├── React Hooks (useState, useEffect)
    ├── Chart.js (Visualizations)
    ├── React-Chartjs-2 (React wrapper)
    └── Axios (HTTP client)

File Structure:
web-frontend/
├── public/
│   └── index.html       # HTML template
├── src/
│   ├── components/
│   │   ├── FileUpload.js      # Upload component
│   │   ├── DataSummary.js     # Display data
│   │   └── HistoryList.js     # History view
│   ├── services/
│   │   └── api.js             # API calls
│   ├── App.js                 # Main component
│   └── index.js               # Entry point
└── package.json               # Dependencies
```

### Desktop Frontend (PyQt5)
```
PyQt5
    ├── QMainWindow (Main window)
    ├── QWidgets (UI components)
    ├── Matplotlib (Charts)
    └── Requests (HTTP client)

File Structure:
desktop-frontend/
├── main.py              # Complete application
└── requirements.txt     # Dependencies

Components:
- EquipmentVisualizerApp (Main window)
- ChartWidget (Matplotlib integration)
- UploadThread (Background file upload)
```

---

## Database Schema

### EquipmentDataset Table
```sql
CREATE TABLE api_equipmentdataset (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    filename VARCHAR(255),
    upload_date DATETIME,
    total_count INTEGER,
    avg_flowrate FLOAT,
    avg_pressure FLOAT,
    avg_temperature FLOAT,
    equipment_types TEXT,
    csv_file VARCHAR(100)
);
```

### EquipmentItem Table
```sql
CREATE TABLE api_equipmentitem (
    id INTEGER PRIMARY KEY,
    dataset_id INTEGER,
    equipment_name VARCHAR(255),
    equipment_type VARCHAR(100),
    flowrate FLOAT,
    pressure FLOAT,
    temperature FLOAT,
    FOREIGN KEY (dataset_id) REFERENCES api_equipmentdataset(id)
);
```

---

## API Request/Response Examples

### Upload CSV
**Request:**
```http
POST /api/upload/ HTTP/1.1
Content-Type: multipart/form-data

file: sample_equipment_data.csv
```

**Response:**
```json
{
  "id": 1,
  "filename": "sample_equipment_data.csv",
  "upload_date": "2026-01-30T12:00:00Z",
  "total_count": 20,
  "avg_flowrate": 191.45,
  "avg_pressure": 35.25,
  "avg_temperature": 85.15,
  "equipment_types": {
    "Reactor": 4,
    "Heat Exchanger": 5,
    "Pump": 6,
    "Distillation Column": 5
  },
  "items": [...]
}
```

### Get Summary
**Request:**
```http
GET /api/summary/ HTTP/1.1
```

**Response:**
```json
[
  {
    "id": 1,
    "filename": "sample_equipment_data.csv",
    "upload_date": "2026-01-30T12:00:00Z",
    "total_count": 20,
    "avg_flowrate": 191.45,
    "avg_pressure": 35.25,
    "avg_temperature": 85.15,
    "equipment_types": {...}
  },
  ...
]
```

---

## Security Features

1. **CORS Protection**
   - Configured to allow web frontend
   - Can be restricted in production

2. **Authentication**
   - Basic authentication support
   - Session-based auth for web
   - Admin panel access control

3. **Input Validation**
   - CSV format verification
   - Required columns check
   - Data type validation

4. **File Upload Safety**
   - Extension validation
   - Size limits (Django default)
   - Sanitized filenames

---

## Performance Considerations

1. **Database Queries**
   - Limited to last 5 datasets
   - Indexed on upload_date
   - Efficient foreign key relationships

2. **File Processing**
   - Pandas for fast CSV parsing
   - Chunked processing for large files
   - Background threads in desktop app

3. **Chart Rendering**
   - Client-side rendering (Chart.js)
   - Cached matplotlib figures
   - Responsive design

---

## Deployment Considerations

### Backend
- Use PostgreSQL in production
- Set DEBUG=False
- Configure static files (WhiteNoise)
- Use environment variables
- Setup HTTPS

### Web Frontend
- Build production bundle: `npm run build`
- Serve static files from Django
- Or deploy to Vercel/Netlify
- Configure proper CORS

### Desktop
- Package with PyInstaller
- Create installers (InnoSetup for Windows)
- Include Python runtime
- Sign the application

---

## Future Enhancements

### Planned Features
1. Real-time data updates (WebSockets)
2. Advanced filtering and search
3. Export to Excel
4. Data comparison tools
5. User management system
6. Cloud storage integration
7. Mobile app (React Native)
8. Automated testing suite

### Scalability
1. Redis for caching
2. Celery for background tasks
3. PostgreSQL for production
4. Load balancing
5. Containerization (Docker)
6. Kubernetes orchestration

---

## Development Workflow

```
1. Plan feature
2. Update backend models/views
3. Update API endpoints
4. Update web frontend components
5. Update desktop application
6. Test all interfaces
7. Update documentation
8. Commit to Git
9. Deploy
```

---

## Testing Strategy

### Backend
- Django unit tests
- API endpoint tests
- Model validation tests

### Frontend
- Component rendering tests
- API integration tests
- User interaction tests

### Desktop
- UI component tests
- API connection tests
- File upload tests

---

**This architecture ensures:**
- ✅ Separation of concerns
- ✅ Scalability
- ✅ Maintainability
- ✅ Code reusability
- ✅ Easy testing
