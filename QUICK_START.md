# 🚀 QUICK START - 4 SIMPLE STEPS

## Step 1: Get Gmail App Password ⏱️ 1 min

1. Go to: https://myaccount.google.com/apppasswords
2. Login with: geosidianx@gmail.com
3. Select **Mail** and **Windows Computer**
4. Click Generate
5. Copy the **16-character password** shown
6. Save it in Notepad (you'll need it next)

---

## Step 2: Create .env File ⏱️ 2 min

1. Open Notepad
2. Paste this (replace PASSWORD with your 16-char password):
   ```
   GMAIL_ADDRESS=geosidianx@gmail.com
   GMAIL_PASSWORD=PASSWORD
   FLASK_ENV=production
   FLASK_DEBUG=0
   SERVER_HOST=localhost
   SERVER_PORT=5000
   ```
3. File → Save As
4. Save location: `c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT\`
5. Filename: `.env` (with the dot, no .txt extension)
6. Close Notepad

---

## Step 3: Install Dependencies ⏱️ 2 min

1. Press **Windows Key + R**
2. Type: `cmd` and press Enter
3. Paste this command and press Enter:
   ```
   cd "c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT" && pip install -r requirements.txt
   ```
4. Wait for it to finish (says "Successfully installed...")
5. Close the command window

---

## Step 4: Start Server ⏱️ 1 click

1. Go to: `c:\Users\JM\Documents\GEOSIDIAN-SIT\`
2. **Double-click** `RUN_SERVER.bat`
3. A black window opens showing: `Running on http://localhost:5000`
4. **DO NOT CLOSE THIS WINDOW** - leave it open

✅ **Backend is now running!**

---

## Test It Works ⏱️ 2 min

1. Open a browser (Chrome, Edge, Firefox)
2. Go to: **http://localhost:5000**
3. Should show: `{ "service": "Geosidian Website Backend", ... }`

✅ **Server is working!**

---

## Test Forms ⏱️ 3 min

### Test Quote Form:
1. Open: `file:///c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT\index.html`
   - Or drag `index.html` into your browser
2. Click **"Get Quote"** button
3. Fill in:
   - Name: Your Name
   - Email: test@example.com
   - Message: This is a test quote request
4. Click **"Send Quote Request"**
5. Should see: "Thank You!" modal
6. Check Gmail (geosidianx@gmail.com) inbox - email should arrive

### Test Contact Form:
1. Open: `file:///c:\Users\JM\Documents\GEOSIDIAN-SIT\GEOSIDIAN-SIT\contact.html`
2. Fill contact form
3. Submit
4. Should see: Success message
5. Check Gmail inbox

### Test Mobile Navigation:
1. Open any HTML page
2. Press **F12** (Developer Tools)
3. Click phone/tablet icon (responsive design)
4. Resize to mobile size
5. Should see hamburger menu ☰
6. Click hamburger
7. Menu should open/close smoothly
8. Click menu links
9. Menu should auto-close

✅ **Everything working!**

---

## Stop the Server ⏱️ 1 click

1. Go to the black command window
2. Press **Ctrl + C**
3. Window closes

---

## If Something Doesn't Work

### "Connection refused" error
**Solution:** Make sure RUN_SERVER.bat window is open

### ".env not found" in command window
**Solution:** Create .env file properly:
- Make sure it's in the right folder
- Make sure filename is `.env` (not `.env.txt`)
- Make sure it has the Gmail password

### Email not received
**Solution:** 
- Check spam folder in Gmail
- Check password in .env is correct
- Restart RUN_SERVER.bat

### "Already in use" error
**Solution:** Power off and restart computer, then run RUN_SERVER.bat again

---

## Regular Use Workflow

Every time you want to test:

1. **Start:** Double-click `RUN_SERVER.bat` (keep window open)
2. **Test:** Open HTML files and test forms
3. **Check:** Look for emails in geosidianx@gmail.com
4. **Stop:** Press Ctrl+C in the command window when done

---

## ✅ All Done!

Your website now has:
- ✅ Working quote forms (with email to geosidianx@gmail.com)
- ✅ Working contact form (with email)
- ✅ Mobile navigation on ALL pages
- ✅ Success messages after form submission

🎉 **Ready to go!**
