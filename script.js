/* Geosidian Website - Central JavaScript Handler
   - Mobile menu toggle for all pages
   - Form submission handling (Quote & Contact forms)
   - Success modal display
   - Mobile device detection
*/

(function(){
    'use strict';

    // ===================================
    // MOBILE MENU TOGGLE
    // ===================================
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const mobileMenu = document.getElementById('mobileMenu');
    
    if(mobileMenuBtn && mobileMenu){
        mobileMenuBtn.addEventListener('click', function(){
            mobileMenu.classList.toggle('hidden');
            mobileMenu.classList.toggle('active');
        });
        
        // Close mobile menu when a link is clicked
        mobileMenu.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', function(){
                mobileMenu.classList.add('hidden');
                mobileMenu.classList.remove('active');
            });
        });
    }

    // ===================================
    // QUOTE FORM SUBMISSION (Netlify-aware)
    // ===================================
    const quoteForm = document.getElementById('quoteForm');
    if (quoteForm) {
        quoteForm.addEventListener('submit', function (e) {
            e.preventDefault();

            const submitBtn = quoteForm.querySelector('button[type="submit"]');
            const originalText = submitBtn ? submitBtn.textContent : 'Send';

            const nameEl = quoteForm.querySelector('input[name="name"]');
            const emailEl = quoteForm.querySelector('input[name="email"]');
            const msgEl = quoteForm.querySelector('textarea[name="message"]');
            const name = nameEl ? nameEl.value.trim() : '';
            const email = emailEl ? emailEl.value.trim() : '';
            const message = msgEl ? msgEl.value.trim() : '';

            if (!name) { alert('Please enter your name'); return; }
            if (!email) { alert('Please enter your email'); return; }
            if (!message || message.length < 10) { alert('Please enter a message (at least 10 characters)'); return; }

            if (submitBtn) { submitBtn.textContent = 'Sending...'; submitBtn.disabled = true; }

            // If this is a Netlify form, submit FormData to the site endpoint
            // If the form specifies a Netlify function, use it (deployed).
            if (quoteForm.hasAttribute('data-netlify-function')) {
                const funcName = quoteForm.getAttribute('data-netlify-function');
                const payload = {};
                new FormData(quoteForm).forEach((v, k) => { payload[k] = v; });

                fetch(`/.netlify/functions/${funcName}`, {
                    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
                }).then(r => {
                    if (!r.ok) throw new Error('Function error');
                    return r.json().catch(() => ({}));
                }).then(data => {
                    if (data && data.success) {
                        quoteForm.reset();
                        const quoteModal = document.getElementById('quoteModal'); if (quoteModal) quoteModal.style.display = 'none';
                        const successModal = document.getElementById('successModal'); if (successModal) successModal.style.display = 'flex';
                    } else {
                        console.error('Function response:', data);
                        alert('Submission failed. Please try again.');
                    }
                }).catch(err => {
                    console.error('Netlify function error:', err);
                    alert('Submission failed. Please try again.');
                }).finally(() => { if (submitBtn) { submitBtn.textContent = originalText; submitBtn.disabled = false; } });

            } else {
                // Fallback: send JSON to configured backend (if any)
                const payload = { name, email, message };
                fetch('/send-quote', {
                    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
                }).then(r => {
                    if (!r.ok) throw new Error('Server error');
                    return r.json();
                }).then(data => {
                    if (data && data.success) {
                        quoteForm.reset();
                        const quoteModal = document.getElementById('quoteModal'); if (quoteModal) quoteModal.style.display = 'none';
                        const successModal = document.getElementById('successModal'); if (successModal) successModal.style.display = 'flex';
                    } else {
                        alert('Error: ' + (data.error || 'Failed to send quote'));
                    }
                }).catch(err => {
                    console.error('Error:', err);
                    alert('Error sending quote.');
                }).finally(() => { if (submitBtn) { submitBtn.textContent = originalText; submitBtn.disabled = false; } });
            }
        });
    }

    // ===================================
    // CONTACT FORM SUBMISSION (Netlify-aware)
    // ===================================
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            e.preventDefault();

            const submitBtn = contactForm.querySelector('button[type="submit"]');
            const originalText = submitBtn ? submitBtn.textContent : 'Send Message';

            const nameEl = contactForm.querySelector('input[name="name"]');
            const emailEl = contactForm.querySelector('input[name="email"]');
            const msgEl = contactForm.querySelector('textarea[name="message"]');
            const name = nameEl ? nameEl.value.trim() : '';
            const email = emailEl ? emailEl.value.trim() : '';
            const message = msgEl ? msgEl.value.trim() : '';

            if (!name) { alert('Please enter your name'); return; }
            if (!email) { alert('Please enter your email'); return; }
            if (!message) { alert('Please enter a message'); return; }

            if (submitBtn) { submitBtn.textContent = 'Sending...'; submitBtn.disabled = true; }

            if (contactForm.hasAttribute('data-netlify-function')) {
                const funcName = contactForm.getAttribute('data-netlify-function');
                const payload = {};
                new FormData(contactForm).forEach((v, k) => { payload[k] = v; });

                fetch(`/.netlify/functions/${funcName}`, {
                    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
                }).then(r => {
                    if (!r.ok) throw new Error('Function error');
                    return r.json().catch(() => ({}));
                }).then(data => {
                    if (data && data.success) {
                        alert('Message sent successfully! We will respond within 24 hours.');
                        contactForm.reset();
                        window.scrollTo({ top: 0, behavior: 'smooth' });
                    } else {
                        console.error('Function response:', data);
                        alert('Submission failed. Please try again.');
                    }
                }).catch(err => {
                    console.error('Netlify function error:', err);
                    alert('Submission failed. Please try again.');
                }).finally(() => { if (submitBtn) { submitBtn.textContent = originalText; submitBtn.disabled = false; } });

            } else {
                // Fallback to backend
                const payload = { name, email, message };
                fetch('/send-contact', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
                    .then(r => { if (!r.ok) throw new Error('Server error'); return r.json(); })
                    .then(data => {
                        if (data && data.success) { alert('Message sent successfully!'); contactForm.reset(); window.scrollTo({ top: 0, behavior: 'smooth' }); }
                        else { alert('Error: ' + (data.error || 'Failed to send message')); }
                    }).catch(err => { console.error('Error:', err); alert('Error sending message.'); })
                    .finally(() => { if (submitBtn) { submitBtn.textContent = originalText; submitBtn.disabled = false; } });
            }
        });
    }

    // ===================================
    // SUCCESS MODAL - CLOSE BUTTONS
    // ===================================
    const successModal = document.getElementById('successModal');
    if(successModal){
        // Close buttons in success modal
        const closeButtons = successModal.querySelectorAll('button');
        closeButtons.forEach(btn => {
            btn.addEventListener('click', function(){
                successModal.style.display = 'none';
            });
        });
        
        // Links in success modal also close it
        const links = successModal.querySelectorAll('a');
        links.forEach(link => {
            link.addEventListener('click', function(){
                successModal.style.display = 'none';
            });
        });
    }

    // ===================================
    // MODAL CLOSE ON BACKGROUND CLICK
    // ===================================
    const quoteModal = document.getElementById('quoteModal');
    if(quoteModal){
        quoteModal.addEventListener('click', function(e){
            if(e.target.id === 'quoteModal'){
                quoteModal.style.display = 'none';
            }
        });
    }

    // ===================================
    // DETECT TOUCH DEVICES
    // ===================================
    if(('ontouchstart' in window) || navigator.maxTouchPoints > 0){
        document.documentElement.classList.add('touch-device');
    }

    // ===================================
    // SMOOTH SCROLL FOR ANCHOR LINKS
    // ===================================
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e){
            const href = this.getAttribute('href');
            if(!href || href === '#') return;
            const target = document.querySelector(href);
            if(target){
                e.preventDefault();
                target.scrollIntoView({behavior: 'smooth', block: 'start'});
            }
        });
    });

    // ===================================
    // LOG INITIALIZATION
    // ===================================
    console.log('✓ Geosidian website initialized');
    console.log('✓ Mobile menu ready');
    console.log('✓ Form handlers active');
    console.log('✓ Backend: http://localhost:5000');

})();

<script>

const menuBtn = document.getElementById("menu-btn");

const navMenu = document.getElementById("nav-menu");
