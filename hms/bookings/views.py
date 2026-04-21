from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from .models import Booking
from doctors.models import Availability
import requests
import sys
import os

# Add hms root to path for calendar_service
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from calendar_service import get_calendar_service, create_calendar_event

EMAIL_SERVICE_URL = "http://127.0.0.1:4000/send-email"

def send_email(action, email, username, extra={}):
    try:
        payload = {"action": action, "email": email, "username": username, **extra}
        requests.post(EMAIL_SERVICE_URL, json=payload, timeout=5)
    except Exception as e:
        print(f"Email error: {e}")

def add_to_calendar(doctor_email, patient_email, doctor_name, patient_name, date, start_time, end_time):
    try:
        service = get_calendar_service()

        # ✅ Event for Doctor's calendar
        create_calendar_event(
            service,
            summary=f"Appointment with {patient_name}",
            date=date,
            start_time=start_time,
            end_time=end_time,
            attendee_email=doctor_email
        )

        # ✅ Event for Patient's calendar
        create_calendar_event(
            service,
            summary=f"Appointment with Dr. {doctor_name}",
            date=date,
            start_time=start_time,
            end_time=end_time,
            attendee_email=patient_email
        )

        print("✅ Calendar events created!")
    except Exception as e:
        print(f"Calendar error: {e}")


@csrf_exempt
def book_slot(request, slot_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    try:
        with transaction.atomic():
            slot = Availability.objects.select_for_update().get(id=slot_id)

            if slot.is_booked:
                return JsonResponse({"error": "Slot already booked"}, status=400)

            slot.is_booked = True
            slot.save()

            Booking.objects.create(
                patient=request.user,
                slot=slot
            )

        # ✅ Send booking confirmation email
        send_email(
            "BOOKING_CONFIRMATION",
            request.user.email,
            request.user.username,
            {
                "doctor": slot.doctor.user.username,
                "date": slot.date.strftime("%Y-%m-%d"),
                "start_time": slot.start_time.strftime("%H:%M"),
                "end_time": slot.end_time.strftime("%H:%M"),
            }
        )

        # ✅ Create Google Calendar events
        add_to_calendar(
            doctor_email=slot.doctor.user.email,
            patient_email=request.user.email,
            doctor_name=slot.doctor.user.username,
            patient_name=request.user.username,
            date=slot.date.strftime("%Y-%m-%d"),
            start_time=slot.start_time.strftime("%H:%M"),
            end_time=slot.end_time.strftime("%H:%M"),
        )

        return JsonResponse({"message": "Slot booked successfully"})

    except Availability.DoesNotExist:
        return JsonResponse({"error": "Slot not found"}, status=404)