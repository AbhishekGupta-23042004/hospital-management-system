import os
os.environ['DJANGO_SETTINGS_MODULE'] = 'hms.settings'

from calendar_service import get_calendar_service, create_calendar_event

# Test connection
service = get_calendar_service()
print("✅ Connected to Google Calendar!")

# Create test event
link = create_calendar_event(
    service,
    summary="Test Appointment",
    date="2026-04-25",
    start_time="10:00",
    end_time="11:00",
    attendee_email="abhish232004@gmail.com"
)
print(f"✅ Event created: {link}")