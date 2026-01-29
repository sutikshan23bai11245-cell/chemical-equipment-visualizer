# ⚡ QUICK COMMAND REFERENCE

Copy and paste these commands! Make sure you're in the right folder.

---

## 🔧 BACKEND SETUP

```bash
# Navigate to backend
cd backend

# Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

**Backend will run on:** http://localhost:8000

---

## 🌐 WEB FRONTEND SETUP

```bash
# Navigate to web-frontend (open NEW terminal)
cd web-frontend

# Install and run
npm install
npm start
```

**Web app will open on:** http://localhost:3000

---

## 🖥️ DESKTOP FRONTEND SETUP

```bash
# Navigate to desktop-frontend (open NEW terminal)
cd desktop-frontend

# Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

---

## 🔄 RESTART EVERYTHING

If something breaks, restart in this order:

### 1. Stop all servers
- Press `Ctrl+C` in each terminal

### 2. Restart Backend
```bash
cd backend
# Activate venv first!
python manage.py runserver
```

### 3. Restart Web
```bash
cd web-frontend
npm start
```

### 4. Restart Desktop
```bash
cd desktop-frontend
# Activate venv first!
python main.py
```

---

## 🐛 COMMON FIXES

### Backend won't start
```bash
cd backend
python manage.py migrate --run-syncdb
python manage.py runserver 8001
```

### Web won't start
```bash
cd web-frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

### Desktop won't start
```bash
cd desktop-frontend
pip install --upgrade PyQt5
python main.py
```

---

## 📦 CREATING NEW SUPERUSER

```bash
cd backend
# Activate venv first!
python manage.py createsuperuser
```

Then access admin at: http://localhost:8000/admin

---

## 🧹 CLEAN START (Nuclear Option)

If EVERYTHING is broken:

```bash
# Delete these folders/files:
backend/db.sqlite3
backend/venv/
web-frontend/node_modules/
desktop-frontend/venv/

# Then run ALL setup commands again from scratch
```

---

## 📊 TEST WITH SAMPLE DATA

Sample CSV is at: `backend/sample_equipment_data.csv`

Upload it through either interface!

---

## 🎥 DEMO VIDEO SCRIPT

1. **Start recording**
2. **Show web app** (30 seconds)
   - Upload CSV
   - Show charts
   - Download PDF
3. **Show desktop app** (30 seconds)
   - Same process
4. **Show history** (30 seconds)
   - Click different datasets
5. **Show PDF report** (30 seconds)
   - Open the downloaded PDF
6. **Stop recording**

Total: ~2-3 minutes

---

## 📤 GITHUB UPLOAD

```bash
# First time only
git init
git add .
git commit -m "Initial commit - Chemical Equipment Visualizer"
git branch -M main
git remote add origin YOUR_REPO_URL
git push -u origin main

# Updates later
git add .
git commit -m "Updated features"
git push
```

---

## 🆘 EMERGENCY CONTACTS

- **Django docs:** https://docs.djangoproject.com/
- **React docs:** https://react.dev/
- **PyQt5 docs:** https://doc.qt.io/qtforpython-5/

---

**Save this file! You'll need these commands often. 📋**
