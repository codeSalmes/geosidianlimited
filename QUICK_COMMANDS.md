# Quick Command Reference

## 🔍 Pre-Deployment Verification

### Step 1: Run Security Audit
```powershell
cd "c:\Users\JM\Documents\GEOSIDIAN-SIT"
python security_check.py
```

**Expected Output:** `security_report.json` with no critical errors.

---

### Step 2: Check All Pages Have Mobile Nav

**Required on each page:**
- services.html
- projects.html
- contact.html

**How to verify:**
1. Open each HTML file
2. Look for: `<button id="mobileMenuBtn">` (hamburger button)
3. Look for: `<form id="quoteForm" name="quote-request">`
4. If missing, copy from index.html mobile nav section

---

### Step 3: Update services.html, projects.html, contact.html

**Files to modify:**
- `services.html`
- `projects.html`
- `contact.html`

**Copy these sections from index.html to each page:**

#### A. Mobile Menu Button (in header)
```html
<!-- Mobile menu button -->
<button id="mobileMenuBtn" class="md:hidden text-gray-700 hover:text-blue-600">
  <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
  </svg>
</button>
```

#### B. Mobile Menu Dropdown
```html
<!-- Mobile menu -->
<div id="mobileMenu" class="md:hidden hidden absolute top-16 left-0 right-0 bg-white border-b">
  <nav class="flex flex-col space-y-2 p-4">
    <a href="index.html" class="text-gray-700 hover:text-blue-600">Home</a>
    <a href="services.html" class="text-gray-700 hover:text-blue-600">Services</a>
    <a href="projects.html" class="text-gray-700 hover:text-blue-600">Projects</a>
    <a href="contact.html" class="text-gray-700 hover:text-blue-600">Contact Us</a>
  </nav>
</div>
```

#### C. Quote Form & Success Modal
Copy the entire `<div id="quoteModal">` and `<div id="successModal">` sections from index.html

---

## 🚀 Netlify Deployment Steps

### Step 1: Initialize Git Repository
```powershell
cd "c:\Users\JM\Documents\GEOSIDIAN-SIT"
git init
git add .
git commit -m "Initial Geosidian website commit"
```

### Step 2: Create GitHub Repository
1. Go to https://github.com/new
2. Create repository name: `geosidian-website`
3. Do NOT initialize with README
4. Click "Create repository"

### Step 3: Push Code to GitHub
```powershell
git remote add origin https://github.com/YOUR_USERNAME/geosidian-website.git
git branch -M main
git push -u origin main
```

### Step 4: Connect to Netlify
1. Visit https://app.netlify.com
2. Click "New site from Git"
3. Select GitHub
4. Select repository: `geosidian-website`
5. Build settings:
   - **Build command:** (leave empty)
   - **Publish directory:** GEOSIDIAN-SIT
6. Click "Deploy site"

### Step 5: Configure Form Notifications
1. Go to Netlify dashboard for your site
2. Click "Forms" tab
3. Click "quote-request" form
4. Click "Form notifications"
5. Add notification: `https://api.netlify.com/netlify/functions/send-email`
6. OR: Set custom email in form settings

---

## ✅ Verification Checklist

### Before Pushing to GitHub
- [ ] `python security_check.py` returns no critical errors
- [ ] All 4 HTML pages have mobile menu button
- [ ] All 4 HTML pages have quote form
- [ ] Quote form has `name="quote-request"` attribute
- [ ] Success modal displays after form submit
- [ ] Navigation has hover underline effect
- [ ] No `app.py` or Flask code in repository
- [ ] `.gitignore` contains `.env`

### After Netlify Deployment
- [ ] Website loads on Netlify URL
- [ ] Mobile menu toggles on small screens
- [ ] Quote form submits without errors
- [ ] Success modal appears after submit
- [ ] Navigation styling looks correct
- [ ] Images load properly
- [ ] Forms dashboard shows submission in Netlify
- [ ] Email notification received at geosidianx@gmail.com

---

## 🐛 Troubleshooting Commands

### If security check fails:
```powershell
python security_check.py
# Review security_report.json for specific issues
```

### If Git push fails:
```powershell
git status  # Check what needs to be staged
git add .
git commit -m "Your message"
git push origin main
```

### If Netlify deployment fails:
1. Check: Is `.gitignore` file present?
2. Check: Are all HTML files in root directory?
3. Check: Is `netlify.toml` present?
4. Redeploy: Click "Deploy site" again in Netlify

### If form doesn't submit:
1. Check browser console (F12) for JavaScript errors
2. Verify form has `method="POST" netlify`
3. Verify form has `name="quote-request"`
4. Check Netlify forms dashboard for submissions
5. Wait 30 seconds after submit (processing time)

---

## 📞 Key Email

**Email for form submissions:** `geosidianx@gmail.com`

**How to configure in Netlify:**
1. Site settings → Forms
2. Form name: "quote-request"
3. Notifications → Add notification
4. Email address: `geosidianx@gmail.com`

---

## 📊 Performance Targets

| Metric | Target | How to Check |
|--------|--------|--------------|
| Lighthouse Score | 90+ | Netlify build logs |
| Mobile Performance | 80+ | Lighthouse |
| Form Submission Time | < 5s | Browser Network tab |
| Page Load | < 3s | DevTools Performance |
| Mobile Menu Toggle | < 300ms | Visual inspection |

---

## 🎯 Status Codes

✅ = Completed  
⚠️ = Warning/Review Needed  
❌ = Critical Issue  
🔄 = In Progress  

---

## 💾 Backup Strategy

**Before deployment:**
```powershell
# Create backup of current state
Compress-Archive -Path "c:\Users\JM\Documents\GEOSIDIAN-SIT" -DestinationPath "GEOSIDIAN-SIT-backup-$(Get-Date -Format 'yyyyMMdd-HHmm').zip"
```

**After deployment:**
- Keep GitHub as main backup
- Keep Netlify automatic backups
- Keep local backup for safety

---

## 🚨 Critical Checklist

Before clicking "Deploy" on Netlify:

- [ ] Is `.env` in `.gitignore`?
- [ ] Is `.gitignore` file present?
- [ ] Are all 4 pages updated with mobile nav?
- [ ] Is form `name="quote-request"` on all pages?
- [ ] Did `security_check.py` pass?
- [ ] Is `netlify.toml` present?
- [ ] Is `script.js` in root directory?
- [ ] Are all images in root directory or relative paths work?

---

**Last Updated:** February 10, 2026  
**Status:** Ready for Production  
**Estimated Deployment Time:** 25 minutes
