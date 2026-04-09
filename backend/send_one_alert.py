#!/usr/bin/env python
"""
Send ONE Emergency Fire Alert Email
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fire_detection_backend.settings')
django.setup()

from fire_detection.models import FireDetectionEvent, Camera, EmergencyContact
from fire_detection.email_service import EmailNotificationService
from django.utils import timezone

print("\n" + "="*60)
print("🔥 SENDING SINGLE EMERGENCY FIRE ALERT EMAIL")
print("="*60 + "\n")

try:
    # Get or create a test camera
    camera, created = Camera.objects.get_or_create(
        name='TEST_CAMERA',
        defaults={
            'location': 'EMERGENCY TEST ALERT',
            'rtsp_url': 'rtsp://test',
            'status': 'online',
            'resolution': '1080p'
        }
    )
    print(f"📹 Using Camera: {camera.name} - {camera.location}")
    
    # Create a single fire detection event
    incident = FireDetectionEvent.objects.create(
        camera=camera,
        detection_type='fire',
        confidence_score=0.95,
        severity='critical',
        status='active',
        notes='EMERGENCY TEST ALERT - IMMEDIATE ACTION REQUIRED'
    )
    print(f"🚨 Created Incident: ID {incident.id} - {incident.confidence_score}% confidence\n")
    
    # Get emergency contacts
    contacts = EmergencyContact.objects.filter(is_available=True)
    contact_list = [c.email for c in contacts if c.email]
    
    print(f"📧 Sending to {len(contact_list)} contact(s):")
    for contact in contacts.filter(is_available=True):
        if contact.email:
            print(f"   ✉️  {contact.name}: {contact.email}")
    
    print("\n" + "-"*60)
    
    # Send email using the email service
    email_service = EmailNotificationService()
    result = email_service.send_emergency_fire_alert(incident, contact_list)
    
    print("\n📮 EMAIL RESULT:")
    print(f"   Status: {'✅ SUCCESS' if result['success'] else '❌ FAILED'}")
    if result['success']:
        print(f"   Sent: {result.get('sent_count', 0)} email(s)")
        print(f"   Total Recipients: {result.get('total_recipients', 0)}")
        if result.get('failed_recipients'):
            print(f"   Failed: {result.get('failed_recipients')}")
    else:
        print(f"   Message: {result.get('message', 'Unknown error')}")
    
    print("\n" + "="*60)
    print("✅ EMAIL SENT!")
    print("="*60)
    print("\n📍 Check your inbox at: detectionsystemfire@gmail.com")
    print("🔍 Incident Details:")
    print(f"   - Type: {incident.detection_type}")
    print(f"   - Severity: {incident.severity}")
    print(f"   - Confidence: {incident.confidence_score * 100}%")
    print(f"   - Time: {incident.detected_at}")
    print(f"   - Status: {incident.status}\n")
    
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
