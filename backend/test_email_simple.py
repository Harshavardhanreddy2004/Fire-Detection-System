#!/usr/bin/env python
"""
Direct Email Notification Test - No User Input Required
"""

import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fire_detection_backend.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from django.core.mail import send_mail, EmailMultiAlternatives
from django.conf import settings
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def run_tests():
    """Run all email tests"""
    print("\n" + "=" * 70)
    print("FIRE DETECTION SYSTEM - EMAIL NOTIFICATION TEST SUITE")
    print("=" * 70)
    
    # Configuration check
    print("\n✓ EMAIL CONFIGURATION:")
    print(f"  Backend: {settings.EMAIL_BACKEND}")
    print(f"  Host: {settings.EMAIL_HOST}:{settings.EMAIL_PORT}")
    print(f"  From Email: {settings.DEFAULT_FROM_EMAIL}")
    print(f"  Username: {settings.EMAIL_HOST_USER}")
    print(f"  TLS Enabled: {settings.EMAIL_USE_TLS}")
    
    test_email = "detectionsystemfire@gmail.com"
    results = {}
    
    # Test 1: Simple Email
    print("\n" + "-" * 70)
    print("TEST 1: Sending Simple Text Email")
    print("-" * 70)
    try:
        send_mail(
            subject="🔥 Fire Detection System - Simple Test",
            message=f"""Hello,

This is Test Email #1 - Simple Text Format

Sent: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
From: {settings.DEFAULT_FROM_EMAIL}

This confirms your email notification system is operational.

Best regards,
Fire Detection System""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[test_email],
            fail_silently=False
        )
        results['simple_email'] = True
        print("✅ Simple text email sent successfully!")
    except Exception as e:
        results['simple_email'] = False
        print(f"❌ Failed: {str(e)}")
        logger.error(f"Error: {str(e)}")
    
    # Test 2: HTML Email
    print("\n" + "-" * 70)
    print("TEST 2: Sending HTML Formatted Email")
    print("-" * 70)
    try:
        html_content = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; }}
                .container {{ background-color: #f4f4f4; padding: 20px; }}
                .card {{ background-color: #fff; padding: 20px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
                .header {{ color: #dc2626; font-size: 24px; margin-bottom: 10px; }}
                .info-box {{ background-color: #f0fdf4; border-left: 4px solid #22c55e; padding: 15px; margin: 15px 0; }}
                .test-label {{ font-weight: bold; color: #1f2937; }}
                .footer {{ color: #666; font-size: 12px; margin-top: 20px; border-top: 1px solid #e5e7eb; padding-top: 10px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="card">
                    <div class="header">🔥 Fire Detection System</div>
                    <h3>Test Email #2 - HTML Format</h3>
                    
                    <p>This is a test of the HTML email formatting system.</p>
                    
                    <div class="info-box">
                        <p><span class="test-label">✅ Status:</span> Email system operational</p>
                        <p><span class="test-label">📧 Recipient:</span> {test_email}</p>
                        <p><span class="test-label">🕐 Sent:</span> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                        <p><span class="test-label">🔐 From:</span> {settings.DEFAULT_FROM_EMAIL}</p>
                    </div>
                    
                    <p>Your emergency fire alerts will be sent in this HTML format for better readability.</p>
                    
                    <div class="footer">
                        This is an automated message from the Fire Detection System.<br>
                        Please keep your contact information up to date.
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        
        msg = EmailMultiAlternatives(
            subject="🔥 Fire Detection System - HTML Test",
            body="This is the plain text version.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[test_email]
        )
        msg.attach_alternative(html_content, "text/html")
        msg.send()
        
        results['html_email'] = True
        print("✅ HTML formatted email sent successfully!")
    except Exception as e:
        results['html_email'] = False
        print(f"❌ Failed: {str(e)}")
        logger.error(f"Error: {str(e)}")
    
    # Test 3: Fire Alert Simulation
    print("\n" + "-" * 70)
    print("TEST 3: Simulating Fire Alert Format")
    print("-" * 70)
    try:
        alert_html = f"""
        <html>
        <head>
            <style>
                .alert-critical {{ background-color: #fef2f2; border-left: 6px solid #dc2626; padding: 20px; }}
                .alert-title {{ color: #991b1b; font-size: 20px; font-weight: bold; }}
                .details {{ margin-top: 15px; }}
                .detail-row {{ margin: 10px 0; }}
                .label {{ color: #374151; font-weight: bold; }}
                .value {{ color: #1f2937; }}
            </style>
        </head>
        <body>
            <div class="alert-critical">
                <div class="alert-title">🚨 FIRE DETECTION ALERT 🚨</div>
                <div class="details">
                    <div class="detail-row">
                        <span class="label">Location:</span>
                        <span class="value">Test Building - Main Entrance</span>
                    </div>
                    <div class="detail-row">
                        <span class="label">Camera:</span>
                        <span class="value">CCTV-001</span>
                    </div>
                    <div class="detail-row">
                        <span class="label">Confidence:</span>
                        <span class="value">95.2%</span>
                    </div>
                    <div class="detail-row">
                        <span class="label">Detection Time:</span>
                        <span class="value">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span>
                    </div>
                    <div class="detail-row">
                        <span class="label">Status:</span>
                        <span class="value">🔴 ACTIVE - IMMEDIATE ACTION REQUIRED</span>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        
        msg = EmailMultiAlternatives(
            subject="🚨 FIRE ALERT - Test Building Main Entrance",
            body="FIRE DETECTION ALERT",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[test_email]
        )
        msg.attach_alternative(alert_html, "text/html")
        msg.send()
        
        results['fire_alert'] = True
        print("✅ Fire alert format test email sent successfully!")
    except Exception as e:
        results['fire_alert'] = False
        print(f"❌ Failed: {str(e)}")
        logger.error(f"Error: {str(e)}")
    
    # Test Results Summary
    print("\n" + "=" * 70)
    print("TEST RESULTS SUMMARY")
    print("=" * 70)
    
    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        test_display = test_name.replace('_', ' ').title()
        print(f"{test_display}: {status}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 70)
    if all_passed:
        print("✅ ALL TESTS PASSED!")
        print("Email notifications are working correctly.")
    else:
        print("❌ SOME TESTS FAILED")
        print("Please check your Gmail credentials and settings.")
    print("=" * 70)
    
    print("\n📝 NEXT STEPS:")
    print("1. Check your inbox at: detectionsystemfire@gmail.com")
    print("2. You should receive 3 test emails")
    print("3. Check spam/promotions folder if not in inbox")
    print("4. If emails don't arrive, ensure:")
    print("   - App Password is correct in settings.py")
    print("   - Gmail 2FA is enabled")
    print("   - App password was generated (not regular password)")
    print("\n")

if __name__ == '__main__':
    try:
        run_tests()
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        logger.error(f"Fatal error: {str(e)}", exc_info=True)
        sys.exit(1)
