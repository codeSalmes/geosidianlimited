# 🚀 Geosidian Website - Complete Backend Setup Guide

## Overview

Your Geosidian website now has a **Python Flask backend** that handles:
- ✅ Quote request submissions
- ✅ Contact form submissions
- ✅ Email delivery to geosidianx@gmail.com
- ✅ Mobile navigation on all pages
- ✅ Form validation and success messages

---

## 📋 Prerequisites

Before you start, make sure you have:
- ✅ **Python 3.7+** installed ([Download](https://www.python.org/downloads/))
- ✅ **Windows Command Prompt** or **PowerShell**
- ✅ **Gmail account** with 2-step verification enabled
- ✅ An **App Password** for Gmail (not your regular password)

---

## 🔧 Step 1: Generate Gmail App Password

The Flask backend needs a special "App Password" to send emails via Gmail:

### Get Your Gmail App Password:

1. Go to **https://myaccount.google.com/apppasswords**
2. Make sure you're logged into your Gmail account (geosidianx@gmail.com)
3. Select **Mail** as the app
4. Select **Windows Computer** (or your device)
5. Google will generate a **16-character password**
6. Copy this password (you'll need it in Step 2)

⚠️ **Important:** This is NOT your Gmail password. It's a special app-only password.

---

## 📝 Step 2: Create .env File

The Flask backend needs a configuration file called `.env`:

### Option A: Manual Creation
1. Open a text editor (Notepad, VS Code, etc.)
2. Create a new file named `.env`
3. Paste this content:

```
GMAIL_ADDRESS=geosidianx@gmail.com
GMAIL_PASSWORD=paste_your_16_char_app_password_here
FLASK_ENV=production
FLASK_DEBUG=0
SERVER_HOST=localhost
SERVER_PORT=5000
```

4. Replace `paste_your_16_char_app_password_here` with your actual App Password from Step 1
5. Save the file to: `c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT\.env`

### Option B: Using Existing .env.example
1. Go to `c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT\`
2. Find the file `.env.example`
3. Copy it and rename to `.env`
4. Open `.env` and replace the password placeholder

---

## ⚙️ Step 3: Install Python Dependencies

The Flask app needs some libraries. Install them:

### Using Command Prompt:

```batch
cd "c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT"
pip install -r requirements.txt
```

This installs:
- Flask (web server)
- flask-cors (cross-origin requests)
- python-dotenv (environment variables)

**Wait for it to complete.** You should see:
```
Successfully installed Flask-2.3.3 flask-cors-4.0.0 ...
```

---

## 🚀 Step 4: Start the Backend Server

Now you're ready to run the server!

### Option A: Use the Startup Script (Easiest)

1. Go to `c:\Users\JM\Documents\GEOSIDIAN-SIT\`
2. **Double-click** `RUN_SERVER.bat`
3. A command window will open showing:
   ```
   =========================================
    Geosidian Website - Backend Server
   =========================================
   
   Starting Flask Backend Server...
   
   Server will run on: http://localhost:5000
   Press Ctrl+C to stop the server
   ```

✅ **The server is now running!**

### Option B: Manual Startup (Command Prompt)

```batch
cd "c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT"
python app.py
```

You should see:
```
 * Running on http://localhost:5000
 * WARNING: This is a development server...
```

---

## ✅ Step 5: Test the Setup

### Test 1: Check Server is Running

1. Open **browser** (Chrome, Edge, Firefox)
2. Go to: **http://localhost:5000**
3. You should see:
   ```json
   {
     "service": "Geosidian Website Backend",
     "version": "1.0.0",
     "endpoints": { ... }
   }
   ```

### Test 2: Test Quote Form

1. Open any Geosidian website page (index.html, services.html, etc.)
2. Click **"Get Quote"** or **"Request Quote"** button
3. Fill in the form:
   - Name: Test User
   - Email: your_email@example.com
   - Message: This is a test message
4. Click **"Send Quote Request"**
5. Success modal should appear with "Thank You!" message
6. Check your email (geosidianx@gmail.com) - you should receive the submission

### Test 3: Test Contact Form

1. Go to `contact.html` page
2. Fill in the contact form
3. Submit it
4. You should see success message
5. Check geosidianx@gmail.com for the email

---

## 🔍 Troubleshooting

### Problem: "Error: 405 Method Not Allowed"

**Solution:** Make sure the Flask backend is running:
- Check that `RUN_SERVER.bat` window is open
- Check the server console shows: `Running on http://localhost:5000`
- Restart the server if needed

### Problem: ".env file not found"

**Solution:** 
- Navigate to `c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT\`
- Create a `.env` file with the Gmail configuration
- See Step 2 above for exact format

### Problem: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```batch
cd "c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT"
pip install -r requirements.txt
```

### Problem: "Address already in use"

**Solution:** Port 5000 is already being used by another application.

Check what's using port 5000:
```batch
netstat -ano | findstr :5000
```

Kill the process:
```batch
taskkill /PID <PID_NUMBER> /F
```

Or change the port in `.env`:
```
SERVER_PORT=5001
```

### Problem: Email not received

**Solution:** Check your Gmail settings:
1. Check that App Password is correct in `.env`
2. Check spam folder in Gmail
3. Make sure 2-step verification is enabled on your Gmail account
4. Check Flask server console for error messages

---

## 📊 How It Works

```
User fills form on website
         ↓
Website sends to Flask backend (http://localhost:5000/send-quote)
         ↓
Flask validates the form data
         ↓
Flask connects to Gmail SMTP server
         ↓
Email sent to geosidianx@gmail.com
         ↓
Success modal shows to user
```

---

## 🎯 Next Steps

### Local Testing:
1. ✅ Start server with `RUN_SERVER.bat`
2. ✅ Test forms on all pages
3. ✅ Verify emails arrive at geosidianx@gmail.com
4. ✅ Test navigation on mobile (hamburger menu)

### Production Deployment:
When you're ready to deploy to Netlify/GitHub:
1. ❌ **Do NOT use this Flask backend on Netlify** (Netlify doesn't support Python servers)
2. ✅ Use **Netlify Functions** or **AWS Lambda** instead
3. OR switch back to **Netlify Forms** (built-in, free)

For now, this Flask backend is for **local development and testing only**.

---

## 📁 File Structure

```
GEOSIDIAN-SIT/
├── RUN_SERVER.bat              ← Start the backend server
│
└── GEOSIDIAN-SIT/
    ├── app.py                  ← Flask backend application
    ├── requirements.txt        ← Python dependencies
    ├── .env.example            ← Example .env file
    ├── .env                    ← Your actual .env (KEEP SECRET!)
    ├── script.js               ← Form handling JavaScript
    ├── index.html              ← Home page with quote form
    ├── services.html           ← Services page with quote form
    ├── projects.html           ← Projects page
    ├── contact.html            ← Contact page with contact form
    └── ... other files
```

---

## 🔐 Security Notes

⚠️ **Important Security Information:**

1. **NEVER commit `.env` to Git** - it contains your Gmail password
2. **NEVER share your `.env` file** with others
3. **NEVER use your real Gmail password** - always use an App Password
4. **.env is already in .gitignore** - it won't be committed to the repo
5. **This Flask backend is local only** - don't deploy to production

---

## 💡 Tips

### Keep Server Running
- Leave the `RUN_SERVER.bat` window open while testing
- Minimize it if you don't want to see it
- It's safe to keep running in the background

### Testing Multiple Times
- You can submit the form as many times as you want
- Each submission will send a new email to geosidianx@gmail.com
- Check `/health` endpoint to verify server is running: http://localhost:5000/health

### View Server Logs
- All activity shows in the Flask console window
- Useful for debugging issues
- Look for error messages if something fails

---

## ❓ Common Questions

**Q: Do I need to run this to test the website locally?**
A: If you want to test forms, yes. If you just want to view the pages without forms, you can open HTML files directly.

**Q: Can I use this on Netlify?**
A: No. Netlify only supports static websites. For production, use Netlify Functions or another backend service.

**Q: What if I want to change the recipient email?**
A: Edit `app.py` and change the `RECIPIENT_EMAIL` variable. It's currently set to `geosidianx@gmail.com`.

**Q: Can multiple people use this backend?**
A: Only if they're on the same computer with the server running. It's local-only.

---

## 📞 Support

If you have issues:

1. **Check the Flask console window** - it shows error messages
2. **Restart the server** - close and re-run `RUN_SERVER.bat`
3. **Check .env file** - make sure Gmail password is correct
4. **Check Gmail settings** - verify App Password is generated correctly

---

**Status:** ✅ Ready for Local Testing  
**Backend Version:** 1.0.0  
**Last Updated:** February 10, 2026
