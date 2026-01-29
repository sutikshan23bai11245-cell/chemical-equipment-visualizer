# 🎓 COMPLETE BEGINNER'S SETUP GUIDE

## What You'll Need Before Starting

1. **A Computer** (Windows, Mac, or Linux)
2. **Internet Connection**
3. **About 30-45 minutes of time**

Don't worry if you've never done this before - I'll explain everything step by step!

---

## Part 1: Install Required Software

### A. Install Python

**What is Python?** It's the programming language our backend uses.

**Windows:**
1. Go to https://www.python.org/downloads/
2. Click "Download Python 3.11.x" (the latest version)
3. Run the installer
4. **IMPORTANT**: Check the box "Add Python to PATH"
5. Click "Install Now"
6. Wait for installation to complete

**Mac:**
1. Open Terminal (search for "Terminal" in Spotlight)
2. Type: `python3 --version`
3. If you see a version number, you're good!
4. If not, install from https://www.python.org/downloads/

**Verify Installation:**
Open Command Prompt (Windows) or Terminal (Mac/Linux) and type:
```bash
python --version
```
You should see something like "Python 3.11.x"

### B. Install Node.js

**What is Node.js?** It's what we need to run our React web frontend.

**All Operating Systems:**
1. Go to https://nodejs.org/
2. Download the "LTS" (Long Term Support) version
3. Run the installer
4. Keep clicking "Next" with default settings
5. Click "Install"

**Verify Installation:**
Open a new Command Prompt/Terminal and type:
```bash
node --version
npm --version
```
Both should show version numbers.

### C. Install Git (Optional but Recommended)

**What is Git?** It helps you manage code and upload to GitHub.

1. Go to https://git-scm.com/downloads
2. Download for your operating system
3. Install with default settings

---

## Part 2: Download the Project

### Option 1: Using Git (If you installed it)
```bash
git clone <your-github-repo-url>
cd chemical-equipment-visualizer
```

### Option 2: Direct Download
1. Download the ZIP file of your project
2. Extract it to a folder (like your Desktop or Documents)
3. Remember where you put it!

---

## Part 3: Terminal/Command Prompt Basics

**Opening Terminal/Command Prompt:**

**Windows:**
- Press `Windows Key + R`
- Type `cmd` and press Enter

**Mac:**
- Press `Command + Space`
- Type "Terminal" and press Enter

**Navigating to Your Project:**
```bash
# Windows example:
cd C:\Users\YourName\Desktop\chemical-equipment-visualizer

# Mac/Linux example:
cd ~/Desktop/chemical-equipment-visualizer
```

**Tip:** You can also drag the folder into Terminal/Command Prompt to get the path!

---

## Part 4: Setup Backend (Django)

### Step-by-Step:

**1. Open Terminal/Command Prompt and navigate to backend folder:**
```bash
cd backend
```

**2. Create a Virtual Environment:**

**What's a virtual environment?** It's like a separate container for Python packages so they don't mess with other projects.

**Windows:**
```bash
python -m venv venv
```

**Mac/Linux:**
```bash
python3 -m venv venv
```

**3. Activate the Virtual Environment:**

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

**You'll know it worked when you see `(venv)` at the start of your command line!**

**4. Install Python Packages:**
```bash
pip install -r requirements.txt
```

This will take a few minutes. You'll see lots of text scrolling - that's normal!

**5. Setup the Database:**
```bash
python manage.py makemigrations
python manage.py migrate
```

**6. Create an Admin Account (Optional):**
```bash
python manage.py createsuperuser
```
Follow the prompts to create a username and password.

**7. Start the Backend Server:**
```bash
python manage.py runserver
```

**Success!** You should see:
```
Starting development server at http://127.0.0.1:8000/
```

**KEEP THIS TERMINAL WINDOW OPEN!** The server needs to stay running.

---

## Part 5: Setup Web Frontend (React)

**1. Open a NEW Terminal/Command Prompt window**
(Don't close the backend one!)

**2. Navigate to web-frontend folder:**
```bash
cd web-frontend
```
(If you're coming from the project root, otherwise adjust the path)

**3. Install Node Packages:**
```bash
npm install
```

This might take 5-10 minutes. Be patient! You'll see a progress bar.

**4. Start the React Development Server:**
```bash
npm start
```

**Success!** Your browser should automatically open to `http://localhost:3000`

If it doesn't, manually open your browser and go to: `http://localhost:3000`

**KEEP THIS TERMINAL WINDOW OPEN TOO!**

---

## Part 6: Setup Desktop Application (PyQt5)

**1. Open ANOTHER NEW Terminal/Command Prompt window**

**2. Navigate to desktop-frontend folder:**
```bash
cd desktop-frontend
```

**3. Create and Activate Virtual Environment:**

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**4. Install PyQt5 Packages:**
```bash
pip install -r requirements.txt
```

**5. Run the Desktop Application:**
```bash
python main.py
```

A window should pop up! This is your desktop app.

---

## Part 7: Testing Everything

### Test 1: Upload a CSV File

**1. Find the sample CSV:**
Look in `backend/sample_equipment_data.csv`

**2. Upload it:**
- **Web**: Click "Upload Equipment Data CSV" button, select the file
- **Desktop**: Click "📁 Upload CSV File" button, select the file

**3. You should see:**
- Statistics appear
- Charts display
- Table fills with data

### Test 2: View History
- Upload the same file again (or a modified version)
- Click on items in the "Upload History" section
- Data should update

### Test 3: Download PDF
- Click "Download PDF Report" button
- Choose where to save it
- Open the PDF to verify it worked

---

## Troubleshooting Common Issues

### Issue: "Python is not recognized"
**Solution:** You need to add Python to PATH
1. Uninstall Python
2. Reinstall and CHECK the "Add to PATH" box

### Issue: "npm is not recognized"
**Solution:** Restart your computer after installing Node.js

### Issue: Backend won't start
**Solution:**
1. Make sure you're in the backend folder
2. Make sure virtual environment is activated (you see `(venv)`)
3. Try: `python manage.py runserver 8001`

### Issue: Port already in use
**Solution:** Something else is using that port
- Backend: Use `python manage.py runserver 8001`
- Frontend: It will ask if you want to use another port, say Yes

### Issue: Web page shows "Cannot connect"
**Solution:** Make sure backend is running on port 8000

### Issue: Desktop app won't start
**Solution:**
1. Make sure backend is running first
2. Check if PyQt5 installed correctly: `pip install PyQt5`

---

## What Each Terminal Does

By the end, you should have **3 terminal windows open:**

1. **Terminal 1 (Backend):** Running Django server on port 8000
2. **Terminal 2 (Web Frontend):** Running React app on port 3000
3. **Terminal 3 (Desktop):** You can close this after opening the desktop app

---

## Stopping the Servers

**To stop a server:**
- Click in the terminal window
- Press `Ctrl + C` (Windows/Linux) or `Command + C` (Mac)

**To deactivate virtual environment:**
```bash
deactivate
```

---

## Creating a Video Demo

### What to Record:

1. **Show the web interface:**
   - Upload a CSV file
   - Show the data summary
   - Show the charts
   - Download a PDF report

2. **Show the desktop application:**
   - Upload the same CSV
   - Show that data matches
   - Download PDF from desktop app

3. **Show history:**
   - Click through different uploads
   - Show that last 5 are stored

### Recording Tools:
- **Windows:** Xbox Game Bar (Windows Key + G)
- **Mac:** QuickTime Player (built-in)
- **Any OS:** OBS Studio (free, download from obsproject.com)

**Keep it 2-3 minutes!**

---

## Uploading to GitHub

### If you haven't already:

1. Create account on github.com
2. Click "New Repository"
3. Name it "chemical-equipment-visualizer"
4. Don't initialize with README (we have one!)

### Upload your code:

```bash
# In your project root folder
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

---

## Final Checklist ✅

Before submitting, make sure:
- [ ] All three parts work (backend, web, desktop)
- [ ] CSV upload works
- [ ] Charts display correctly
- [ ] PDF generation works
- [ ] Code is on GitHub
- [ ] README.md is included
- [ ] Video demo is recorded (2-3 minutes)
- [ ] Filled out submission form

---

## Need More Help?

If you're stuck:
1. Read the error message carefully
2. Google the error message
3. Check you followed each step exactly
4. Make sure all terminal windows are in the right folders
5. Try restarting your computer and starting over

**Remember:** Every developer gets stuck sometimes. Debugging is part of the learning process!

**You've got this! 💪**
