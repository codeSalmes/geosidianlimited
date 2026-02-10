# Geosidian Email Backend Setup Guide

## Overview
This Python Flask backend handles email submissions from the Geosidian website contact form and sends them to geosidianx@gmail.com.

## Features
✅ Mobile-friendly navigation (hamburger menu for small screens)  
✅ Quote form submission via Python backend  
✅ Email sent directly to geosidianx@gmail.com  
✅ HTML formatted emails  
✅ Error handling and validation  
✅ CORS enabled for cross-origin requests  

## Quick Setup

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Gmail App Password

1. Go to [Google Account](https://myaccount.google.com)
2. Click **Security** in the left menu
3. Enable **2-Step Verification** (if not already enabled)
4. Search for **"App passwords"**
5. Select **Mail** → **Windows Computer** (or your device)
6. Google will generate a **16-character password**
7. Copy this password

### 3. Create Environment File

Create a `.env` file in the project root:
```
GMAIL_EMAIL=geosidianx@gmail.com
GMAIL_PASSWORD=xxxx xxxx xxxx xxxx
```

Replace `xxxx xxxx xxxx xxxx` with your 16-character app password (spaces included as shown by Google).

### 4. Run the Server

```bash
python app.py
```

You should see:
```
Starting server on http://localhost:5000
```

## Website Configuration

The HTML file is already configured to send form data to the Python backend:
- Form posts to `/send-email` endpoint
- Mobile hamburger menu works on screens < 768px
- Phone number changed to `tel:+254735877124` (standard format)

## Mobile Features

### Hamburger Menu (Mobile Navigation)
- Shows on screens < 768px (md breakpoint)
- Includes: Home, Services, Projects, Clients, Contact Us
- Auto-closes when a link is clicked
- Smooth toggle animation

### Responsive Quote Form
- Mobile-optimized input fields
- Touch-friendly buttons
- Responsive padding and text sizes

## API Endpoints

### POST /send-email
Sends a quote request email

**Request Body:**
```json
{
    "email": "user@example.com",
    "name": "John Doe",
    "message": "I need surveying services..."
}
```

**Response Success:**
```json
{
    "success": true,
    "message": "Quote request sent successfully!"
}
```

**Response Error:**
```json
{
    "success": false,
    "message": "Error description"
}
```

### GET /health
Health check endpoint - returns `{"status": "ok"}`

## Deployment Options

### Option 1: Local Development (Current)
- Run `python app.py`
- Website must be served locally
- Backend runs on `http://localhost:5000`

### Option 2: Production Server (Heroku, PythonAnywhere, etc.)

1. Push code to GitHub
2. Deploy Flask app to hosting service
3. Set environment variables on hosting platform
4. Update website form endpoint to production URL:
   - Change `/send-email` to `https://your-domain.com/send-email`

### Option 3: AWS Lambda / Google Cloud Functions
- Refactor code for serverless architecture
- Use SendGrid, AWS SES, or similar services

## Troubleshooting

### "Email authentication failed"
- Check your 16-character app password is correct
- Make sure 2-Step Verification is enabled
- Regenerate app password if needed

### "Connection refused" (form won't submit)
- Ensure Flask server is running (`python app.py`)
- Check if port 5000 is in use
- Clear browser cache and try again

### Emails not arriving
- Check spam/junk folder
- Verify recipient email in code: `RECIPIENT_EMAIL = 'geosidianx@gmail.com'`
- Check server logs for errors

## File Structure

```
GEOSIDIAN-SIT/
├── index.html              (Main website with mobile nav)
├── services.html           (Services page)
├── projects.html           (Projects page)
├── contact.html            (Contact page)
├── app.py                  (Python Flask backend)
├── requirements.txt        (Python dependencies)
├── .env.example            (Example environment file)
├── .env                    (Actual config - create this, don't commit)
└── script.js               (Additional JavaScript)
```

## Security Notes

⚠️ **Important:**
- Never commit `.env` file to GitHub
- Keep app password private
- Validate all user inputs (done in backend)
- Use HTTPS in production
- Consider rate limiting for production

## Support

For issues:
1. Check error messages in browser console (F12)
2. Check Flask server logs
3. Verify `.env` file exists and has correct credentials
4. Test endpoint: `http://localhost:5000/health`

---

**Website Updated:** February 10, 2026  
**Created By:** Geosidian Development Team
