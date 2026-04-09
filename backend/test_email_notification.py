#!/usr/bin/env python
"""
Test Email Notification System
Run this script to test if email notifications are working correctly
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fire_detection_backend.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from django.core.mail import send_mail
from django.conf import settings
from fire_detection.email_service import EmailNotificationService
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_email_configuration():
    """Test basic email configuration"""
    print("=" * 60)
    print("TESTING EMAIL NOTIFICATION SYSTEM")
    print("=" * 60)
    
    print("\n1. Checking Email Configuration...")
    print(f"   EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
    print(f"   EMAIL_HOST: {settings.EMAIL_HOST}")
    print(f"   EMAIL_PORT: {settings.EMAIL_PORT}")
    print(f"   EMAIL_USE_TLS: {settings.EMAIL_USE_TLS}")
    print(f"   EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
    print(f"   DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
    
    return True

def test_send_simple_email(recipient_email):
    """Test sending a simple email"""
    print("\n2. Testing Simple Email Send...")
    try:
        subject = "🔥 Fire Detection System - Test Email"
        message = """
Hello,

This is a test email from the Fire Detection System.

If you receive this message, your email configuration is working correctly!

Test Details:
- Email Backend: Django SMTP
- From: """ + settings.DEFAULT_FROM_EMAIL + """
- Timestamp: """ + str(__import__('datetime').datetime.now()) + """

You will receive emergency fire detection alerts at this email address.

Best regards,
Fire Detection System
"""
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient_email],
            fail_silently=False
        )
        
        print(f"   ✅ Simple email sent successfully to {recipient_email}")
        return True
        
    except Exception as e:
        print(f"   ❌ Failed to send simple email: {str(e)}")
        logger.error(f"Email send error: {str(e)}")
        return False

def test_send_html_email(recipient_email):
    """Test sending an HTML email"""
    print("\n3. Testing HTML Email with Styling...")
    try:
        from django.core.mail import EmailMultiAlternatives
        
        subject = "🔥 Fire Detection System - HTML Test Email"
        text_content = "This is the plain text version of the email."
        html_content = """
        <html>
        <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
            <div style="background-color: #fff; padding: 20px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                <h2 style="color: #dc2626; margin-bottom: 20px;">🔥 Fire Detection System</h2>
                <h3>Test Email - HTML Format</h3>
                
                <p>This is a test HTML email to verify that the Fire Detection System can send formatted notifications.</p>
                
                <div style="background-color: #f0fdf4; border-left: 4px solid #22c55e; padding: 15px; margin: 20px 0;">
                    <p><strong>✅ Status:</strong> Email system is operational</p>
                    <p><strong>📧 Recipient:</strong> """ + recipient_email + """</p>
                    <p><strong>🕐 Time:</strong> """ + str(__import__('datetime').datetime.now()) + """</p>
                </div>
                
                <p>You will receive fire detection alerts in this format.</p>
                
                <hr style="margin: 20px 0;">
                <p style="color: #666; font-size: 12px;">
                    This is an automated message from Fire Detection System.<br>
                    Please keep this contact information updated.
                </p>
            </div>
        </body>
        </html>
        """
        
        msg = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[recipient_email]
        )
        msg.attach_alternative(html_content, "text/html")
        msg.send()
        
        print(f"   ✅ HTML email sent successfully to {recipient_email}")
        return True
        
    except Exception as e:
        print(f"   ❌ Failed to send HTML email: {str(e)}")
        logger.error(f"HTML email send error: {str(e)}")
        return False

def test_email_service(recipient_email, contact_name="Test Contact"):
    """Test the EmailNotificationService"""
    print("\n4. Testing EmailNotificationService...")
    try:
        service = EmailNotificationService()
        success = service.send_test_email(recipient_email, contact_name)
        
        if success:
            print(f"   ✅ Service test email sent successfully to {recipient_email}")
            return True
        else:
            print(f"   ❌ Service test email failed")
            return False
            
    except Exception as e:
        print(f"   ❌ Error testing email service: {str(e)}")
        logger.error(f"Service test error: {str(e)}")
        return False

def main():
    """Main test function"""
    print("\n" + "=" * 60)
    print("FIRE DETECTION SYSTEM - EMAIL NOTIFICATION TEST")
    print("=" * 60)
    
    # Test configuration
    test_email_configuration()
    
    # Get test email address
    test_email = input("\nEnter the email address to send test to: ").strip()
    
    if not test_email:
        print("❌ No email address provided. Exiting...")
        return
    
    contact_name = input("Enter a contact name (optional, press Enter for default): ").strip() or "Test User"
    
    print(f"\nSending test emails to: {test_email}")
    print("Please wait...\n")
    
    results = {
        'config': test_email_configuration(),
        'simple_email': test_send_simple_email(test_email),
        'html_email': test_send_html_email(test_email),
        'service': test_email_service(test_email, contact_name),
    }
    
    print("\n" + "=" * 60)
    print("TEST RESULTS SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for test_name, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name.upper()}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ ALL TESTS PASSED - Email notifications are working!")
    else:
        print("❌ SOME TESTS FAILED - Please check your configuration")
    print("=" * 60)
    
    print("\n📝 NEXT STEPS:")
    print("1. Check the test emails in your inbox")
    print("2. Verify that all emails arrived successfully")
    print("3. If emails didn't arrive, check the following:")
    print("   - Gmail account credentials are correct")
    print("   - App password is set correctly in settings.py")
    print("   - Less secure app access is enabled (if not using app password)")
    print("   - Check spam folder")
    print("\n")

if __name__ == '__main__':
    main()
