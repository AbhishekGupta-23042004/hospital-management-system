from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Availability, Doctor
from bookings.models import Booking
from datetime import datetime
import json

# ✅ 1. View to List Slots
def get_available_slots(request):
    slots = Availability.objects.filter(is_booked=False, date__gte=datetime.today().date())
    
    data = []
    for s in slots:
        data.append({
            "id": s.id,
            "doctor": s.doctor.user.username,
            "specialization": s.doctor.specialization,
            "date": s.date.strftime("%Y-%m-%d"),
            "start_time": s.start_time.strftime("%H:%M"),
            "end_time": s.end_time.strftime("%H:%M"),
        })
    return JsonResponse(data, safe=False)

# ✅ 2. View to Add Slots (Doctor only)
@csrf_exempt
def add_slot(request):
    if request.method == 'POST':
        try:
            doctor = Doctor.objects.get(user=request.user)
        except Doctor.DoesNotExist:
            return JsonResponse({"error": "Only doctors can add slots"}, status=403)

        date = request.POST.get('date')
        start = request.POST.get('start')
        end = request.POST.get('end')

        if not date or not start or not end:
            return JsonResponse({"error": "All fields required"}, status=400)

        if datetime.strptime(date, "%Y-%m-%d").date() >= datetime.today().date():
            Availability.objects.create(
                doctor=doctor,
                date=date,
                start_time=start,
                end_time=end
            )
            return JsonResponse({"message": "Slot added successfully!"}, status=201)
        else:
            return JsonResponse({"error": "Cannot add slots in the past"}, status=400)

    return JsonResponse({"error": "Invalid method"}, status=405)

# ✅ 3. View to Get Doctor's Bookings
def my_bookings(request):
    try:
        doctor = Doctor.objects.get(user=request.user)
        bookings = Booking.objects.filter(slot__doctor=doctor)
        data = []
        for b in bookings:
            data.append({
                "id": b.id,
                "patient": b.patient.username,
                "date": b.slot.date.strftime("%Y-%m-%d"),
                "start_time": b.slot.start_time.strftime("%H:%M"),
                "end_time": b.slot.end_time.strftime("%H:%M"),
            })
        return JsonResponse(data, safe=False)
    except Doctor.DoesNotExist:
        return JsonResponse({"error": "Not a doctor"}, status=403)