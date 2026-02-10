# Geosidian - Land Surveying Services Website

A professional, mobile-responsive website for Geosidian, a premier land surveying company in Kenya.

## Project Overview

Geosidian provides comprehensive surveying services including:
- Land Surveying
- Construction Surveying  
- GIS Mapping
- Drone Surveying
- Utility Surveying
- Legal Surveying

## Features

✅ **Responsive Design** - Mobile-first approach using Tailwind CSS  
✅ **SEO Optimized** - Meta tags, schema.org structured data, sitemap  
✅ **Contact Forms** - AJAX-enabled forms via Formspree  
✅ **Performance** - Lazy-loaded images, minified CSS via CDN  
✅ **Accessibility** - Semantic HTML, ARIA labels  
✅ **Security** - HTTPS-ready, no sensitive data in frontend  

## File Structure

```
├── GEOSIDIAN WEBSITE.html    # Homepage
├── services.html              # Services page  
├── projects.html              # Portfolio/Projects page
├── contact.html               # Contact page
├── script.js                  # Centralized JavaScript
├── 16.png                     # Logo
├── robots.txt                 # SEO - Search engine crawling
├── sitemap.xml                # SEO - Page sitemap
├── .htaccess                  # Server configuration
├── README.md                  # This file
└── assets/                    # Images (CHAKA ERAIL BEST.jpg, etc.)
```

## Quick Start (Local Testing)

1. Clone or download the repository
2. Open `GEOSIDIAN WEBSITE.html` in a modern browser
3. Test forms, navigation, and responsive design

## Deployment Instructions

### Prerequisites
- A web hosting provider (shared hosting or VPS)
- Support for HTTPS/SSL
- Apache server with mod_rewrite (for .htaccess) or equivalent on your platform

### Steps

1. **Upload Files**
   - Upload all files to your web hosting root directory
   - Ensure proper file permissions (644 for files, 755 for directories)

2. **Configure Domain**
   - Point your domain (geosidian.co.ke) to the hosting provider
   - Wait 24-48 hours for DNS propagation

3. **Enable HTTPS**
   - Install SSL certificate (Let's Encrypt recommended - free)
   - Update all links in HTML to use `https://geosidian.co.ke`
   - The .htaccess file automatically redirects HTTP to HTTPS

4. **Submit to Search Engines**
   - Google: Add sitemap at https://search.google.com/search-console
   - Bing: Add sitemap at https://www.bing.com/webmasters
   - Update social media with site URL

5. **Test Deployment**
   - Test all links and forms
   - Verify mobile responsiveness
   - Check console for errors (F12 in browser)
   - Test form submission via contact page

### Form Configuration

Forms are currently set to post to Formspree endpoint: `https://formspree.io/f/xzzzwdnz`

**To change the email:**
1. Go to https://formspree.io
2. Create a new form
3. Update `action="https://formspree.io/f/YOUR_FORM_ID"` in all HTML files
4. Replace with your new form ID

### Performance Optimization

- Images are lazy-loaded (loading="lazy")
- CSS via Tailwind CDN
- JavaScript is centralized in script.js
- Gzip compression enabled via .htaccess

## Mobile Responsiveness

All pages are optimized for:
- Mobile (320px+)
- Tablet (768px+)
- Desktop (1024px+)
- Large screens (1280px+)

Test using browser DevTools or tools like Google Mobile-Friendly Test.

## SEO Features

✅ Meta descriptions on all pages  
✅ Open Graph tags for social sharing  
✅ Canonical URLs  
✅ Schema.org LocalBusiness structured data  
✅ XML sitemap  
✅ robots.txt for search engine crawling  
✅ Mobile-first responsive design  
✅ Fast page load times  

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile browsers (iOS Safari, Chrome Android)

## Contact Information

- **Email:** geosidianx@gmail.com
- **Phone:** +254 735 877 124
- **Address:** P.O BOX 31198-00600, Ngara, Nairobi, Kenya

## Maintenance

### Regular Updates
- Update sitemap.xml when adding/removing pages
- Test all forms monthly
- Monitor Google Search Console for errors
- Update Open Graph images if needed

### Analytics Setup
Add Google Analytics to all pages:
1. Create a Google Analytics account
2. Get your Tracking ID (G-XXXXXXXXXX)
3. Add to each page's `<head>`:
```html
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
```

## Troubleshooting

**Issue: Forms not sending**
- Check browser console (F12) for errors
- Verify Formspree endpoint is correct
- Test with Formspree directly

**Issue: Images not loading**
- Verify image file names match exactly (case-sensitive on Linux servers)
- Check file permissions (644)
- Test alt text displays

**Issue: HTTPS not working**
- Verify SSL certificate is installed on server
- Check .htaccess rewrite rules are enabled
- Contact hosting provider

**Issue: Site slow**
- Enable gzip compression (.htaccess included)
- Use a CDN for images
- Minimize HTTP requests
- Use Google PageSpeed Insights for detailed analysis

## License

All content © 2025 Geosidian. All rights reserved.

## Support

For technical issues or deployment questions, contact your web hosting provider or a web developer.
