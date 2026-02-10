#!/usr/bin/env python3
"""
Geosidian Website Backend - Form Submission & Email Service
Handles quote requests and contact form submissions
Sends emails to geosidianx@gmail.com
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv
import logging
from datetime import datetime

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
GMAIL_ADDRESS = os.getenv('GMAIL_ADDRESS', 'geosidianx@gmail.com')
GMAIL_PASSWORD = os.getenv('GMAIL_PASSWORD')  # Use App Password for Gmail
RECIPIENT_EMAIL = 'geosidianx@gmail.com'
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587

def send_email(subject, body, sender_email, sender_name):
    """
    Send email via Gmail SMTP
    
    Args:
        subject: Email subject
        body: HTML email body
        sender_email: Sender's email address
        sender_name: Sender's name
    
    Returns:
        tuple: (success: bool, message: str)
    """
    try:
        # Create message
        message = MIMEMultipart('alternative')
        message['Subject'] = subject
        message['From'] = f"{sender_name} <{GMAIL_ADDRESS}>"
        message['To'] = RECIPIENT_EMAIL
        
        # Create plain text and HTML versions
        timestamp = datetime.now().strftime('%d %B %Y at %H:%M:%S')
        
        text_body = f"""
═════════════════════════════════════════════════════════
                    GEOSIDIAN LIMITED
              New Submission from Website
═════════════════════════════════════════════════════════

CLIENT INFORMATION
─────────────────────────────────────────────────────────
Full Name:  {sender_name}
Email:      {sender_email}
Submitted:  {timestamp}

MESSAGE CONTENT
─────────────────────────────────────────────────────────
{body}

═════════════════════════════════════════════════════════
Please respond to this submission at your earliest convenience.
This is an automated message from the Geosidian website.
═════════════════════════════════════════════════════════
        """.strip()
        
        html_body = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; background: #f9f9f9; padding: 20px; }}
        .email-wrapper {{ background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
        .header {{ background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%); color: white; padding: 40px 20px; text-align: center; }}
        .header h1 {{ font-size: 28px; margin-bottom: 5px; font-weight: 600; }}
        .header p {{ font-size: 14px; opacity: 0.9; }}
        .content {{ padding: 30px; }}
        .section {{ margin-bottom: 25px; }}
        .section-title {{ font-size: 14px; font-weight: 700; color: #1e40af; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 12px; padding-bottom: 8px; border-bottom: 2px solid #e0e7ff; }}
        .info-row {{ margin-bottom: 12px; display: flex; padding: 8px 0; }}
        .info-label {{ font-weight: 600; color: #1e40af; min-width: 120px; }}
        .info-value {{ color: #555; flex: 1; }}
        .message-box {{ background: #f0f4ff; padding: 15px; border-left: 4px solid #3b82f6; border-radius: 4px; margin-top: 10px; }}
        .message-box p {{ white-space: pre-wrap; word-wrap: break-word; color: #333; font-size: 14px; line-height: 1.6; }}
        .footer {{ background: #f9f9f9; padding: 20px; text-align: center; border-top: 1px solid #e0e7ff; font-size: 12px; color: #666; }}
        .footer-logo {{ color: #1e40af; font-weight: 700; font-size: 14px; margin-bottom: 8px; }}
        .divider {{ height: 1px; background: #e0e7ff; margin: 20px 0; }}
        .highlight {{ background: #fef3c7; padding: 2px 4px; border-radius: 3px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="email-wrapper">
            <!-- Header -->
            <div class="header">
                <h1>🗺️ GEOSIDIAN LIMITED</h1>
                <p>New Submission from Website</p>
            </div>
            
            <!-- Content -->
            <div class="content">
                <!-- Client Section -->
                <div class="section">
                    <div class="section-title">📋 Client Information</div>
                    <div class="info-row">
                        <span class="info-label">Name:</span>
                        <span class="info-value"><strong>{sender_name}</strong></span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">Email:</span>
                        <span class="info-value"><a href="mailto:{sender_email}" style="color: #3b82f6; text-decoration: none;"><strong>{sender_email}</strong></a></span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">Submitted:</span>
                        <span class="info-value"><strong>{timestamp}</strong></span>
                    </div>
                </div>
                
                <div class="divider"></div>
                
                <!-- Message Section -->
                <div class="section">
                    <div class="section-title">💬 Message Content</div>
                    <div class="message-box">
                        <p>{body.replace(chr(10), '<br>')}</p>
                    </div>
                </div>
                
                <div class="divider"></div>
                
                <!-- Call to Action -->
                <div class="section" style="text-align: center; padding: 20px; background: #eff6ff; border-radius: 6px;">
                    <p style="margin: 0; color: #1e40af; font-weight: 600;">
                        ⏱️ Please respond to this client within <span class="highlight">24 hours</span> for best results.
                    </p>
                </div>
            </div>
            
            <!-- Footer -->
            <div class="footer">
                <div class="footer-logo">🗺️ GEOSIDIAN LIMITED</div>
                <p style="margin: 8px 0; color: #666;">
                    📍 P.O BOX 31198-00600, Ngara, Nairobi, Kenya<br>
                    📞 +254 735 877 124<br>
                    📧 geosidianx@gmail.com
                </p>
                <p style="margin-top: 15px; font-size: 11px; color: #999;">
                    This is an automated message from the Geosidian website submission system.<br>
                    © 2026 Geosidian Limited. All rights reserved.
                </p>
            </div>
        </div>
    </div>
</body>
</html>
        """.strip()
        
        part1 = MIMEText(text_body, 'plain')
        part2 = MIMEText(html_body, 'html')
        
        message.attach(part1)
        message.attach(part2)
        
        # Send email
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(GMAIL_ADDRESS, GMAIL_PASSWORD)
            server.sendmail(GMAIL_ADDRESS, RECIPIENT_EMAIL, message.as_string())
        
        logger.info(f"Email sent successfully from {sender_email}")
        return True, "Email sent successfully"
        
    except smtplib.SMTPAuthenticationError:
        error_msg = "SMTP Authentication failed. Check Gmail credentials and App Password."
        logger.error(error_msg)
        return False, error_msg
    except smtplib.SMTPException as e:
        error_msg = f"SMTP error: {str(e)}"
        logger.error(error_msg)
        return False, error_msg
    except Exception as e:
        error_msg = f"Error sending email: {str(e)}"
        logger.error(error_msg)
        return False, error_msg

@app.route('/send-quote', methods=['POST'])
def send_quote():
    """
    Handle quote request form submission
    Expected POST data:
    - name: Full name
    - email: Email address
    - message: Quote message
    """
    try:
        data = request.get_json() or request.form
        
        # Validate required fields
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        message_text = data.get('message', '').strip()
        
        if not name:
            return jsonify({'success': False, 'error': 'Name is required'}), 400
        if not email:
            return jsonify({'success': False, 'error': 'Email is required'}), 400
        if not message_text:
            return jsonify({'success': False, 'error': 'Message is required'}), 400
        
        # Validate email format
        if '@' not in email or '.' not in email.split('@')[1]:
            return jsonify({'success': False, 'error': 'Invalid email format'}), 400
        
        # Send email
        subject = f"New Quote Request from {name}"
        success, message = send_email(subject, message_text, email, name)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Quote request received! We will respond within 24 hours.'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 500
            
    except Exception as e:
        logger.error(f"Error in send_quote: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'An error occurred processing your request'
        }), 500

@app.route('/send-contact', methods=['POST'])
def send_contact():
    """
    Handle contact form submission
    Expected POST data:
    - name: Full name
    - email: Email address
    - phone: Phone number (optional)
    - subject: Message subject
    - message: Message text
    """
    try:
        data = request.get_json() or request.form
        
        # Validate required fields
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        subject = data.get('subject', 'Contact Form Submission').strip()
        message_text = data.get('message', '').strip()
        phone = data.get('phone', '').strip()
        
        if not name:
            return jsonify({'success': False, 'error': 'Name is required'}), 400
        if not email:
            return jsonify({'success': False, 'error': 'Email is required'}), 400
        if not message_text:
            return jsonify({'success': False, 'error': 'Message is required'}), 400
        
        # Validate email format
        if '@' not in email or '.' not in email.split('@')[1]:
            return jsonify({'success': False, 'error': 'Invalid email format'}), 400
        
        # Build message body
        body = message_text
        if phone:
            body = f"Phone: {phone}\n\n{body}"
        
        # Send email
        subject_line = f"Contact Form: {subject} - From {name}"
        success, message = send_email(subject_line, body, email, name)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Message received! We will respond within 24 hours.'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 500
            
    except Exception as e:
        logger.error(f"Error in send_contact: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'An error occurred processing your request'
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'service': 'Geosidian Email Service'}), 200

@app.route('/', methods=['GET'])
def index():
    """Root endpoint"""
    return jsonify({
        'service': 'Geosidian Website Backend',
        'version': '1.0.0',
        'endpoints': {
            'POST /send-quote': 'Send quote request',
            'POST /send-contact': 'Send contact form',
            'GET /health': 'Health check'
        }
    }), 200

if __name__ == '__main__':
    # Check if Gmail credentials are configured
    if not GMAIL_PASSWORD:
        logger.warning("WARNING: GMAIL_PASSWORD not set in .env file")
        logger.warning("Email functionality will not work. Please configure .env file.")
    
    # Run Flask app
    app.run(
        host='localhost',
        port=5000,
        debug=False,
        use_reloader=False
    )
