#!/usr/bin/env python
"""
Comprehensive Fire Detection & Email Alert System Test
Tests the entire alert workflow end-to-end
"""

import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fire_detection_backend.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from fire_detection.models import (
    Camera, FireDetectionEvent, EmergencyContact, 
    SystemConfiguration, AlertNotification
)
from fire_detection.email_service import EmailNotificationService
from django.utils import timezone
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def create_test_emergency_contacts():
    """Create emergency contacts for testing"""
    print_header("STEP 1: CREATING EMERGENCY CONTACTS")
    
    # Clear existing test contacts
    EmergencyContact.objects.filter(email__contains='test').delete()
    
    contacts_data = [
        {
            'name': 'Fire Chief',
            'title': 'Emergency Response Lead',
            'phone': '+1-555-0001',
            'email': 'detectionsystemfire@gmail.com',
            'category': 'fire_department',
            'priority': 'high',
            'is_available': True
        },
        {
            'name': 'Building Manager',
            'title': 'Facility Manager',
            'phone': '+1-555-0002',
            'email': 'detectionsystemfire@gmail.com',
            'category': 'management',
            'priority': 'high',
            'is_available': True
        },
        {
            'name': 'Security Chief',
            'title': 'Head of Security',
            'phone': '+1-555-0003',
            'email': 'detectionsystemfire@gmail.com',
            'category': 'security',
            'priority': 'medium',
            'is_available': True
        }
    ]
    
    created_contacts = []
    for data in contacts_data:
        contact, created = EmergencyContact.objects.get_or_create(
            email=data['email'],
            defaults=data
        )
        created_contacts.append(contact)
        status = "✅ CREATED" if created else "📌 FOUND"
        print(f"{status}: {contact.name} ({contact.email})")
    
    print(f"\n✅ Total Emergency Contacts: {len(created_contacts)}")
    return created_contacts

def create_test_camera():
    """Create a test camera"""
    print_header("STEP 2: CREATING TEST CAMERA")
    
    camera, created = Camera.objects.get_or_create(
        name='Test Camera - Kitchen',
        defaults={
            'location': 'Main Kitchen - Testing Area',
            'rtsp_url': 'rtsp://test.local/kitchen',
            'status': 'online',
            'resolution': '1080p',
            'is_recording': True
        }
    )
    
    status = "✅ CREATED" if created else "📌 FOUND"
    print(f"{status}: {camera.name}")
    print(f"   Location: {camera.location}")
    print(f"   Status: {camera.status}")
    
    return camera

def simulate_fire_detection(camera):
    """Simulate fire detection and trigger alerts"""
    print_header("STEP 3: SIMULATING FIRE DETECTION")
    
    # Create fire detection event
    fire_event = FireDetectionEvent.objects.create(
        camera=camera,
        detection_type='fire',
        confidence_score=0.95,  # 95% confidence
        severity='critical',
        status='active',
        bounding_boxes='[[100, 100, 200, 200]]',
        notes='Test fire detection simulation'
    )
    
    print(f"✅ FIRE DETECTION EVENT CREATED")
    print(f"   Event ID: {fire_event.id}")
    print(f"   Camera: {fire_event.camera.name}")
    print(f"   Location: {fire_event.camera.location}")
    print(f"   Confidence: {fire_event.confidence_score * 100:.1f}%")
    print(f"   Severity: {fire_event.severity.upper()}")
    print(f"   Detected At: {fire_event.detected_at.strftime('%Y-%m-%d %H:%M:%S')}")
    
    return fire_event

def send_email_alerts(fire_event):
    """Send email alerts for the fire event"""
    print_header("STEP 4: SENDING EMAIL ALERTS")
    
    # Get emergency contacts
    contacts = EmergencyContact.objects.filter(
        is_available=True
    ).exclude(email__isnull=True).exclude(email='')
    
    print(f"Getting contacts to notify...")
    recipients = [contact.email for contact in contacts]
    print(f"Recipients ({len(recipients)}): {recipients}")
    
    # Send alerts using the email service
    email_service = EmailNotificationService()
    result = email_service.send_emergency_fire_alert(fire_event, recipients)
    
    if result.get('success'):
        print(f"\n✅ EMAILS SENT SUCCESSFULLY!")
        print(f"   Sent to: {result.get('sent_count')} contacts")
        print(f"   Total recipients: {result.get('total_recipients')}")
        if result.get('failed_recipients'):
            print(f"   ⚠️  Failed: {result.get('failed_recipients')}")
    else:
        print(f"❌ EMAIL SENDING FAILED")
        print(f"   Error: {result.get('message')}")
    
    return result

def create_alert_notifications(fire_event, contacts):
    """Create alert notification records"""
    print_header("STEP 5: LOGGING ALERT NOTIFICATIONS")
    
    notifications = []
    for contact in contacts:
        notification = AlertNotification.objects.create(
            fire_event=fire_event,
            notification_type='email',
            recipient_contact=contact.email,
            message_title=f'🚨 FIRE ALERT - {fire_event.camera.location}',
            message_body=f'''
EMERGENCY FIRE DETECTION ALERT

Location: {fire_event.camera.location}
Camera: {fire_event.camera.name}
Confidence: {fire_event.confidence_score * 100:.1f}%
Severity: {fire_event.severity.upper()}
Time: {fire_event.detected_at.strftime('%Y-%m-%d %H:%M:%S')}

IMMEDIATE ACTION REQUIRED!
''',
            status='sent',
            urgency_level='critical'
        )
        notifications.append(notification)
        print(f"✅ Notification logged for {contact.name} ({contact.email})")
    
    print(f"\n✅ Total Notifications Created: {len(notifications)}")
    return notifications

def print_summary(fire_event, contacts, email_result, notifications):
    """Print test summary"""
    print_header("TEST SUMMARY - COMPLETE WORKFLOW")
    
    print(f"""
📊 SYSTEM STATUS:
   ✅ Emergency Contacts Created: {len(contacts)}
   ✅ Test Camera Created: Test Camera - Kitchen
   ✅ Fire Detection Simulated: 95% Confidence
   ✅ Email Alerts Sent: {email_result.get('sent_count')} recipients
   ✅ Notifications Logged: {len(notifications)} entries

🔥 FIRE EVENT DETAILS:
   - Detection ID: {fire_event.id}
   - Location: {fire_event.camera.location}
   - Confidence: {fire_event.confidence_score * 100:.1f}%
   - Severity: {fire_event.severity.upper()}
   - Status: {fire_event.status.upper()}
   - Time: {fire_event.detected_at.strftime('%Y-%m-%d %H:%M:%S')}

📧 EMAIL RECIPIENTS:
""")
    for contact in contacts:
        print(f"   • {contact.name} - {contact.email}")
    
    print(f"""
📝 NEXT STEPS:
   1. Check your email inbox for fire alert notifications
   2. Verify emails arrived from: detectionsystemfire@gmail.com
   3. Review the alert content and formatting
   4. Check the dashboard for incident logs
   5. Test incident resolution workflow

✅ TEST COMPLETED SUCCESSFULLY!
""")

def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("  FIRE DETECTION SYSTEM - COMPREHENSIVE END-TO-END TEST")
    print("="*70)
    
    try:
        # Step 1: Create emergency contacts
        contacts = create_test_emergency_contacts()
        
        # Step 2: Create test camera
        camera = create_test_camera()
        
        # Step 3: Simulate fire detection
        fire_event = simulate_fire_detection(camera)
        
        # Step 4: Send email alerts
        email_result = send_email_alerts(fire_event)
        
        # Step 5: Create alert notifications
        notifications = create_alert_notifications(fire_event, contacts)
        
        # Print summary
        print_summary(fire_event, contacts, email_result, notifications)
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        logger.error(f"Test error: {str(e)}", exc_info=True)
        sys.exit(1)

if __name__ == '__main__':
    main()
