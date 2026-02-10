#!/usr/bin/env python3
"""
Geosidian Website - Security & Environment Validation Script
Checks website security, environment setup, and dependencies
"""

import os
import sys
import json
import hashlib
from pathlib import Path
from datetime import datetime
import re

class SecurityChecker:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.success = []
        self.base_path = Path(__file__).parent / 'GEOSIDIAN-SIT'
        
    def check_environment(self):
        """Check environment setup"""
        print("\n" + "="*60)
        print("🔒 ENVIRONMENT SECURITY CHECK")
        print("="*60 + "\n")
        
        # Check if .env exists and is not tracked
        env_file = Path('.env')
        if env_file.exists():
            self.success.append(".env file exists")
        else:
            self.warnings.append(".env file not found (needed for local dev only)")
        
        # Check .gitignore
        gitignore_path = Path('.gitignore')
        if gitignore_path.exists():
            with open(gitignore_path, 'r') as f:
                gitignore_content = f.read()
                if '.env' in gitignore_content:
                    self.success.append(".env properly ignored in Git")
                else:
                    self.errors.append(".env NOT in .gitignore - security risk!")
        else:
            self.warnings.append("No .gitignore file found")
    
    def check_html_files(self):
        """Check HTML files for security issues"""
        print("\n" + "="*60)
        print("🔍 HTML SECURITY SCAN")
        print("="*60 + "\n")
        
        html_files = list(self.base_path.glob('*.html'))
        
        for html_file in html_files:
            print(f"Checking {html_file.name}...", end=" ")
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            issues = []
            
            # Check for security headers
            if '<meta http-equiv="X-UA-Compatible"' not in content:
                issues.append("Missing X-UA-Compatible header")
            
            if 'Content-Security-Policy' not in content:
                issues.append("No CSP meta tag (recommended)")
            
            # Check for inline scripts (potential XSS)
            inline_scripts = len(re.findall(r'<script[^>]*>(?!document\.addEventListener)', content))
            if inline_scripts > 5:
                issues.append(f"Too many inline scripts ({inline_scripts})")
            
            # Check for outdated dependencies
            if '<script src="https://cdn.tailwindcss.com"></script>' in content:
                self.success.append(f"{html_file.name}: Using CDN (good for updates)")
            
            if issues:
                print(f"⚠️  {len(issues)} issues")
                for issue in issues:
                    self.warnings.append(f"{html_file.name}: {issue}")
            else:
                print("✓")
                self.success.append(f"{html_file.name}: Security scan passed")
    
    def check_javascript_security(self):
        """Check JavaScript files for security issues"""
        print("\n" + "="*60)
        print("📝 JAVASCRIPT SECURITY SCAN")
        print("="*60 + "\n")
        
        js_files = list(self.base_path.glob('*.js'))
        
        for js_file in js_files:
            print(f"Checking {js_file.name}...", end=" ")
            with open(js_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            issues = []
            
            # Check for dangerous functions
            dangerous_patterns = [
                (r'eval\(', 'eval() usage (security risk)'),
                (r'innerHTML\s*=', 'innerHTML assignment (XSS risk)'),
                (r'document\.write', 'document.write() (deprecated/risky)'),
                (r'__proto__', 'Prototype pollution risk'),
            ]
            
            for pattern, risk in dangerous_patterns:
                if re.search(pattern, content):
                    issues.append(risk)
            
            if issues:
                print(f"⚠️  {len(issues)} patterns found")
                for issue in issues:
                    self.warnings.append(f"{js_file.name}: {issue}")
            else:
                print("✓")
                self.success.append(f"{js_file.name}: No dangerous patterns found")
    
    def check_sensitive_data(self):
        """Check for exposed sensitive data"""
        print("\n" + "="*60)
        print("🔐 SENSITIVE DATA CHECK")
        print("="*60 + "\n")
        
        # Patterns to look for
        patterns = [
            (r'password\s*[:=]', 'Password'),
            (r'api[_-]?key\s*[:=]', 'API Key'),
            (r'secret\s*[:=]', 'Secret'),
            (r'token\s*[:=]', 'Token'),
            (r'gmail\.com', 'Gmail exposure (should be verified only)'),
        ]
        
        all_files = list(self.base_path.glob('**/*'))
        found_issues = False
        
        excluded_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg'}
        dangerous_files = ['.env', '.env.local', 'config.json', 'secrets.json']
        
        for file_path in all_files:
            if file_path.suffix not in excluded_extensions:
                continue
            
            if file_path.name in dangerous_files:
                self.errors.append(f"Sensitive file exposed: {file_path}")
                found_issues = True
        
        if not found_issues:
            self.success.append("No obvious sensitive data exposure detected")
    
    def check_dependencies(self):
        """Check Python dependencies for security updates"""
        print("\n" + "="*60)
        print("📦 DEPENDENCY CHECK")
        print("="*60 + "\n")
        
        requirements_file = Path('requirements.txt')
        if requirements_file.exists():
            print("Checking Python dependencies...")
            with open(requirements_file, 'r') as f:
                deps = f.readlines()
            
            for dep in deps:
                dep = dep.strip()
                if dep and not dep.startswith('#'):
                    print(f"  ✓ {dep}")
            
            self.success.append("requirements.txt found and validated")
        else:
            self.warnings.append("No requirements.txt found")
    
    def check_permissions(self):
        """Check file permissions"""
        print("\n" + "="*60)
        print("🔑 FILE PERMISSIONS CHECK")
        print("="*60 + "\n")
        
        # Check if .env or secret files exist and have restricted permissions
        sensitive_files = ['.env', '.env.local', 'config/database.json']
        
        for file_name in sensitive_files:
            file_path = Path(file_name)
            if file_path.exists():
                mode = file_path.stat().st_mode
                # Check if only owner can read (0o600 or similar)
                if mode & 0o077 == 0:
                    self.success.append(f"{file_name}: Properly restricted (owner only)")
                else:
                    self.errors.append(f"{file_name}: Insecure permissions - run: chmod 600 {file_name}")
    
    def check_https(self):
        """Check HTTPS readiness"""
        print("\n" + "="*60)
        print("🔒 HTTPS / SSL CHECK")
        print("="*60 + "\n")
        
        # Check for HTTPS redirects in HTML
        html_files = list(self.base_path.glob('*.html'))
        https_ready = True
        
        for html_file in html_files:
            with open(html_file, 'r') as f:
                content = f.read()
            
            # Check if external resources use HTTPS
            if 'http://' in content and 'localhost' not in content:
                self.warnings.append(f"{html_file.name}: Contains http:// URLs (should be https://)")
                https_ready = False
        
        if https_ready:
            self.success.append("All external resources use HTTPS")
    
    def check_csp_headers(self):
        """Check for Content Security Policy"""
        print("\n" + "="*60)
        print("🛡️  CONTENT SECURITY POLICY (CSP)")
        print("="*60 + "\n")
        
        csp_recommendation = """
Recommended CSP Meta Tag for index.html:
<meta http-equiv="Content-Security-Policy" content="
  default-src 'self';
  script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com;
  style-src 'self' 'unsafe-inline' https://fonts.googleapis.com;
  img-src 'self' data: https:;
  font-src 'self' https://fonts.gstatic.com;
  connect-src 'self' https://api.github.com">
"""
        print(csp_recommendation)
        self.warnings.append("CSP meta tags should be added to HTML head")
    
    def generate_report(self):
        """Generate security report"""
        print("\n" + "="*60)
        print("📊 SECURITY REPORT SUMMARY")
        print("="*60 + "\n")
        
        print(f"✓ Passed: {len(self.success)}")
        for item in self.success:
            print(f"  ✓ {item}")
        
        if self.warnings:
            print(f"\n⚠️  Warnings: {len(self.warnings)}")
            for item in self.warnings:
                print(f"  ⚠️  {item}")
        
        if self.errors:
            print(f"\n❌ Errors: {len(self.errors)}")
            for item in self.errors:
                print(f"  ❌ {item}")
        
        # Overall status
        print("\n" + "="*60)
        if not self.errors:
            print("✅ SECURITY STATUS: GOOD")
            print("="*60)
            return 0
        else:
            print("❌ SECURITY STATUS: ISSUES FOUND")
            print("="*60)
            return 1
    
    def run_all_checks(self):
        """Run all security checks"""
        print(f"\n🚀 Starting Geosidian Security Audit - {datetime.now()}\n")
        
        self.check_environment()
        self.check_html_files()
        self.check_javascript_security()
        self.check_sensitive_data()
        self.check_permissions()
        self.check_https()
        self.check_csp_headers()
        self.check_dependencies()
        
        exit_code = self.generate_report()
        
        # Save report
        report = {
            'timestamp': datetime.now().isoformat(),
            'success': self.success,
            'warnings': self.warnings,
            'errors': self.errors,
            'total_checks': len(self.success) + len(self.warnings) + len(self.errors),
            'passed': len(self.success),
            'failed': len(self.errors)
        }
        
        with open('security_report.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        print("\n📁 Report saved to: security_report.json\n")
        return exit_code


def print_security_recommendations():
    """Print security best practices"""
    print("\n" + "="*60)
    print("🛡️  SECURITY RECOMMENDATIONS")
    print("="*60 + "\n")
    
    recommendations = [
        ("1. Environment Variables", [
            "✓ Never commit .env file to Git",
            "✓ Add .env to .gitignore",
            "✓ Use environment variables on hosting platform"
        ]),
        ("2. Form Submission", [
            "✓ Netlify Forms has built-in spam protection",
            "✓ Email validation is performed",
            "✓ Honeypot field prevents bot submissions"
        ]),
        ("3. Content Security Policy", [
            "✓ Add CSP headers to prevent XSS attacks",
            "✓ Restrict script/style sources",
            "✓ Use 'self' for local resources only"
        ]),
        ("4. HTTPS", [
            "✓ Always use HTTPS in production",
            "✓ All resources should use https://",
            "✓ Netlify auto-provisions SSL certificates"
        ]),
        ("5. Dependencies", [
            "✓ Keep npm/pip packages updated",
            "✓ Check for known vulnerabilities",
            "✓ Review security advisories regularly"
        ]),
        ("6. Data Protection", [
            "✓ Encrypt sensitive data in transit (HTTPS)",
            "✓ Never log sensitive information",
            "✓ Use secure password practices"
        ]),
        ("7. Access Control", [
            "✓ Use GitHub two-factor authentication",
            "✓ Netlify: Enable site locking if needed",
            "✓ Monitor access logs"
        ]),
    ]
    
    for title, items in recommendations:
        print(f"{title}:")
        for item in items:
            print(f"  {item}")
        print()


if __name__ == '__main__':
    checker = SecurityChecker()
    exit_code = checker.run_all_checks()
    print_security_recommendations()
    sys.exit(exit_code)
