from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

# Import views
from accounts.views import signup, user_login, current_user
from doctors.views import add_slot, get_available_slots, my_bookings
from bookings.views import book_slot

urlpatterns = [
    # ✅ Home route
    path('', lambda request: HttpResponse("HMS Backend Running ✅")),

    # ⚙️ Admin
    path('admin/', admin.site.urls),

    # 🔐 Authentication
    path('signup/', signup),
    path('login/', user_login),
    path('current-user/', current_user),

    # 🩺 Doctor
    path('add-slot/', add_slot),
    path('available-slots/', get_available_slots),
    path('my-bookings/', my_bookings),  # ✅ NEW

    # 📅 Booking
    path('book/<int:slot_id>/', book_slot),
]