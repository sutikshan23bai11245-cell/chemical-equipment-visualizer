# 🎯 TERMINAL COMMANDS - VISUAL GUIDE

## What You'll See in Your Terminal

This guide shows you EXACTLY what you'll see when running commands.

---

## STEP 1: Navigate to Project

**What you type:**
```bash
cd chemical-equipment-visualizer
```

**What you'll see:**
```
C:\Users\YourName> cd chemical-equipment-visualizer
C:\Users\YourName\chemical-equipment-visualizer>
```

The path changes! ✅

---

## STEP 2: Backend Setup

### Creating Virtual Environment

**What you type:**
```bash
cd backend
python -m venv venv
```

**What you'll see:**
```
C:\Users\YourName\chemical-equipment-visualizer> cd backend
C:\Users\YourName\chemical-equipment-visualizer\backend> python -m venv venv
[waits 10-15 seconds]
C:\Users\YourName\chemical-equipment-visualizer\backend>
```

A `venv` folder appears! ✅

### Activating Virtual Environment

**What you type (Windows):**
```bash
venv\Scripts\activate
```

**What you'll see:**
```
C:\Users\YourName\chemical-equipment-visualizer\backend> venv\Scripts\activate
(venv) C:\Users\YourName\chemical-equipment-visualizer\backend>
```

Notice the **(venv)** at the start! This means it worked! ✅

**What you type (Mac/Linux):**
```bash
source venv/bin/activate
```

**What you'll see:**
```
~/chemical-equipment-visualizer/backend$ source venv/bin/activate
(venv) ~/chemical-equipment-visualizer/backend$
```

### Installing Packages

**What you type:**
```bash
pip install -r requirements.txt
```

**What you'll see:**
```
(venv) C:\...\backend> pip install -r requirements.txt
Collecting Django==4.2.7
  Downloading Django-4.2.7-py3-none-any.whl (8.0 MB)
     ━━━━━━━━━━━━━━━━━━━━━━━━━━ 8.0/8.0 MB 5.2 MB/s eta 0:00:00
Collecting djangorestframework==3.14.0
  Downloading djangorestframework-3.14.0-py3-none-any.whl (1.1 MB)
     ━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.1/1.1 MB 8.3 MB/s eta 0:00:00
[... lots more lines ...]
Installing collected packages: ...
Successfully installed Django-4.2.7 djangorestframework-3.14.0 ...
```

Lots of text! This is normal and good! ✅

### Database Setup

**What you type:**
```bash
python manage.py makemigrations
```

**What you'll see:**
```
(venv) C:\...\backend> python manage.py makemigrations
Migrations for 'api':
  api\migrations\0001_initial.py
    - Create model EquipmentDataset
    - Create model EquipmentItem
```

**Then type:**
```bash
python manage.py migrate
```

**What you'll see:**
```
(venv) C:\...\backend> python manage.py migrate
Operations to perform:
  Apply all migrations: admin, api, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  [... more lines ...]
  Applying api.0001_initial... OK
```

All "OK"s mean success! ✅

### Starting Server

**What you type:**
```bash
python manage.py runserver
```

**What you'll see:**
```
(venv) C:\...\backend> python manage.py runserver
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
January 30, 2026 - 12:00:00
Django version 4.2.7, using settings 'equipment_project.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

**This means:** Backend is running! ✅

**IMPORTANT:** Leave this terminal open!

---

## STEP 3: Web Frontend Setup

### Open NEW Terminal!

**What you type:**
```bash
cd web-frontend
```

**What you'll see:**
```
C:\Users\YourName> cd chemical-equipment-visualizer\web-frontend
C:\Users\YourName\chemical-equipment-visualizer\web-frontend>
```

### Installing Node Packages

**What you type:**
```bash
npm install
```

**What you'll see:**
```
C:\...\web-frontend> npm install

added 1492 packages, and audited 1493 packages in 2m

234 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities
```

Takes 2-5 minutes! ✅

### Starting React

**What you type:**
```bash
npm start
```

**What you'll see:**
```
C:\...\web-frontend> npm start

Compiled successfully!

You can now view chemical-equipment-visualizer-web in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.1.x:3000

Note that the development build is not optimized.
To create a production build, use npm run build.

webpack compiled successfully
```

**Browser opens automatically!** ✅

**If browser doesn't open, go to:** http://localhost:3000

**IMPORTANT:** Leave this terminal open too!

---

## STEP 4: Desktop Frontend Setup

### Open ANOTHER NEW Terminal!

**What you type:**
```bash
cd desktop-frontend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**What you'll see:**
```
C:\Users\YourName> cd chemical-equipment-visualizer\desktop-frontend
C:\...\desktop-frontend> python -m venv venv
[waits...]
C:\...\desktop-frontend> venv\Scripts\activate
(venv) C:\...\desktop-frontend> pip install -r requirements.txt
[lots of installation text...]
Successfully installed PyQt5-5.15.10 ...
```

### Running Desktop App

**What you type:**
```bash
python main.py
```

**What you'll see:**
```
(venv) C:\...\desktop-frontend> python main.py
[A window pops up on your screen!]
```

**Desktop app window opens!** ✅

---

## Normal Running Status

After everything is set up, you should have:

### Terminal 1 (Backend):
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
[Cursor blinking, waiting...]
```

### Terminal 2 (Web):
```
webpack compiled successfully
[Cursor blinking, waiting...]
```

### Terminal 3 (Desktop):
```
(You can close this after the app opens)
```

### Your Browser:
- Shows the web interface at http://localhost:3000

### Desktop App Window:
- Shows the PyQt5 application

---

## When You Upload a CSV

### In Backend Terminal, you'll see:
```
[30/Jan/2026 12:00:00] "POST /api/upload/ HTTP/1.1" 201 1234
[30/Jan/2026 12:00:01] "GET /api/summary/ HTTP/1.1" 200 567
```

Numbers like `201` and `200` = Success! ✅

### In Web Terminal, you'll see:
```
[updates quietly, might not show anything]
```

### In Browser:
- Charts appear
- Data table fills
- Success message shows

---

## Stopping Everything

### To Stop Backend:
1. Click in the backend terminal
2. Press `Ctrl + C`

**You'll see:**
```
^C
Quit the server.
(venv) C:\...\backend>
```

### To Stop Web:
1. Click in the web terminal
2. Press `Ctrl + C`

**You'll see:**
```
^C
webpack 5.x.x compiled successfully in xxxxx ms
(venv) C:\...\web-frontend>
```

### To Close Desktop App:
- Just close the window, or press `Ctrl + C` in its terminal

---

## Common Error Messages (Don't Panic!)

### "python is not recognized"
```
'python' is not recognized as an internal or external command
```
**Fix:** Install Python and check "Add to PATH"

### "npm is not recognized"
```
'npm' is not recognized as an internal or external command
```
**Fix:** Install Node.js, then restart computer

### "Port 8000 already in use"
```
Error: That port is already in use.
```
**Fix:** Something is already using port 8000
**Solution:** Type `python manage.py runserver 8001` instead

### "ModuleNotFoundError"
```
ModuleNotFoundError: No module named 'django'
```
**Fix:** You forgot to activate virtual environment!
**Solution:** Run `venv\Scripts\activate` first

### Web says "Cannot connect"
```
Error: Network Error
Unable to connect to backend
```
**Fix:** Backend isn't running
**Solution:** Start the backend server first

---

## Successful Upload Flow

When you successfully upload a CSV, terminals show:

**Backend:**
```
[30/Jan/2026 12:00:00] "POST /api/upload/ HTTP/1.1" 201 2048
```

**Web Browser:**
```
✓ Upload successful!
[Data appears]
```

**Desktop App:**
```
[Status bar shows: "Upload successful!"]
[Charts update]
```

---

## Quick Health Check

**Is everything working?**

✅ Backend terminal shows "Starting development server"
✅ Web terminal shows "webpack compiled successfully"  
✅ Browser shows the web interface
✅ Desktop app window is open
✅ Can upload CSV file
✅ Charts and data appear

**If all checked:** You're good to go! 🎉

---

## Pro Tips

1. **Keep terminals organized:**
   - Label Terminal 1 as "BACKEND"
   - Label Terminal 2 as "WEB"
   - Label Terminal 3 as "DESKTOP"

2. **Check for (venv):**
   - Always look for `(venv)` before running Python commands
   - If missing, activate it again

3. **Save terminal history:**
   - Keep terminals open while working
   - Easy to see errors if something breaks

4. **Test one at a time:**
   - Start backend → test it works
   - Then start web → test it works
   - Then start desktop → test it works

---

**Remember:** Green text usually = good, Red text usually = error! 🚦
