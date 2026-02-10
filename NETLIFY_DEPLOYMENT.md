# Geosidian Website - Netlify Deployment Guide

## Overview
This guide shows how to deploy the Geosidian website on Netlify with form handling using **Netlify Forms**.

## What is Netlify Forms?
✅ **Zero Cost** - Free form handling  
✅ **No Backend Required** - Works with static sites  
✅ **Spam Protection** - Built-in honeypot field  
✅ **Email Notifications** - Get form submissions via email  
✅ **Mobile Responsive** - Works on all devices  

## Quick Start

### Step 1: Deploy to Netlify

1. **Install Netlify CLI** (optional but recommended):
   ```bash
   npm install -g netlify-cli
   ```

2. **Push your website to GitHub**:
   - Create a new GitHub repository
   - Push the `GEOSIDIAN-SIT` folder
   - Include: `index.html`, `services.html`, `projects.html`, `contact.html`, `script.js`, all images

3. **Connect to Netlify**:
   - Go to [netlify.com](https://netlify.com)
   - Sign up with GitHub
   - Click "New site from Git"
   - Select your repository
   - Build settings: Leave blank (static site)
   - Deploy!

### Step 2: Set Up Netlify Forms

**No extra setup needed!** The form already has the required attributes:
```html
<form name="quote-request" method="POST" netlify netlify-honeypot="bot-field">
```

Netlify automatically detects this on deployment.

### Step 3: Receive Submissions

1. Go to your Netlify site dashboard
2. Click **Forms** tab
3. Select **quote-request** form
4. Configure notifications:
   - Click **Settings** → **Form notifications**
   - Add email: `geosidianx@gmail.com`
   - Select: "Send notifications for new submissions"

## Form Features

### Mobile Responsive ✅
- Hamburger menu on small screens
- Touch-friendly buttons and inputs
- Auto-scaling text sizes

### Spam Protection ✅
- Honeypot field (hidden spam trap)
- Netlify's spam filtering
- Rate limiting included

### User Feedback ✅
- Success message on submission
- Modal closes automatically
- Form resets after sending

## File Structure for Deployment

```
your-github-repo/
├── GEOSIDIAN-SIT/
│   ├── index.html          ✓ Main page
│   ├── services.html       ✓ Services page
│   ├── projects.html       ✓ Projects page
│   ├── contact.html        ✓ Contact page
│   ├── script.js           ✓ Navigation scripts
│   ├── 16.png              ✓ Logo
│   ├── CHAKA ERAIL BEST.jpg
│   ├── meru.jpg
│   ├── kisumu.jpg
│   ├── NAYUKI.jpg
│   └── ... (all other images)
├── netlify.toml            (optional)
└── README.md
```

### Optional: Create netlify.toml

In your repo root, create `netlify.toml`:

```toml
[build]
  command = ""
  publish = "GEOSIDIAN-SIT"

[build.environment]
  NODE_ENV = "production"

[context.production]
  command = ""
  environment = { NODE_VERSION = "18" }
```

## Testing Locally Before Deployment

1. **Test the form locally**:
   ```bash
   npm install -g netlify-cli
   netlify dev
   ```
   This simulates Netlify locally at `http://localhost:8888`

2. **Submit test form**:
   - Click "Get Quote"
   - Fill in test data
   - Submit
   - Check if success message appears

3. **Check Netlify dashboard**:
   - Forms should show submissions under the Forms tab

## Troubleshooting

### Form not submitting
- Make sure `name="quote-request"` is on the form ✓
- Make sure `method="POST"` is set ✓
- Make sure `netlify` attribute is present ✓
- Deploy to Netlify (won't work on local file://)

### Not receiving emails
1. Check Netlify Forms dashboard for submissions
2. Check spam/junk folder
3. Verify email in form notifications settings
4. Check Netlify site logs for errors

### Mobile menu not working
- Clear browser cache (Ctrl+Shift+Delete)
- Hard refresh (Ctrl+F5)
- Test on different browser

## Environment Variables (Optional)

If you need to store secrets (not needed for basic setup):

1. Go to site settings → Build & Deploy → Environment
2. Add variables:
   ```
   SITE_NAME=Geosidian
   ADMIN_EMAIL=geosidianx@gmail.com
   ```

## Custom Domain (Optional)

1. Go to Netlify dashboard → Site settings
2. Click **Domain management**
3. Add your custom domain (e.g., geosidian.co.ke)
4. Update DNS records as instructed

## Admin Features

### View Submissions
- Netlify dashboard → Forms → quote-request
- See all submissions with timestamps
- Download as CSV

### Set Notifications
- Forms → Settings → Form notifications
- Email, Slack, or Webhook
- One per submission or daily digest

### Configure Spam Filtering
- Forms → Settings → Spam filtering
- Enable/disable Netlify's spam detection
- Review flagged submissions

## API Access (Advanced)

Get submissions via API:
```bash
curl -H "Authorization: Bearer YOUR_NETLIFY_TOKEN" \
  https://api.netlify.com/api/v1/sites/YOUR_SITE_ID/forms
```

## Performance & Limits

| Feature | Limit |
|---------|-------|
| Free Tier Forms | 100 submissions/month |
| File Size | 5GB total |
| Bandwidth | 100GB/month |
| Build Time | 300 minutes/month |
| Concurrent Builds | 1 |

For more submissions, upgrade to Netlify Pro ($19/month).

## Support

- **Netlify Docs**: https://docs.netlify.com/forms/overview/
- **Contact Netlify**: https://netlify.com/support

## No Python Backend Required! 🎉

✅ Form submission: Handled by Netlify  
✅ Email notification: Handled by Netlify  
✅ Spam protection: Built-in  
✅ Mobile responsive: Already included  

Just deploy and go! The website is now fully functional on Netlify. 🚀

---

**Last Updated:** February 10, 2026  
**Compatible With:** Netlify, GitHub Pages (with Formspree alternative)
